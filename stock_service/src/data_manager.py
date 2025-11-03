"""
Data Management Module
======================
Handle download and storage of historical time series and calculations
and caching of expected return, volatilities, correlations and covariances

the internal storage is done in polars.DataFrame
downloads are based on yfinance. if proxy is needed then set YFIN_PROXY env

.. author:: Marek Ozana
.. date:: 2024-03
"""

import argparse
import logging
import os
from pathlib import Path
from datetime import date
import datetime
import re
from typing import Optional
import calendar
from typing_extensions import Self
from sqlalchemy import create_engine

from filelock import FileLock
import certifi
import numpy as np
import polars as pl
import polars.selectors as cs
import requests
import yfinance as yf

logger: logging.Logger = logging.getLogger(__name__)


class DataManager:
    FUND_COLS: list = [
        pl.col("id").cast(pl.Int16),
        pl.col("name").cast(pl.Utf8),
        pl.col("long_name").cast(pl.Utf8),
        pl.col("yahoo").cast(pl.Utf8),
        pl.col("portf").cast(pl.Utf8),
        pl.col("exp_ret").cast(pl.Float64),
    ]
    PRICE_COLS: list = [
        pl.col("fund_id").cast(pl.Int16),
        pl.col("date").cast(pl.Date),
        pl.col("price").cast(pl.Float64),
    ]

    def __init__(
            self,
            db_url: str,
            start_date: datetime.date = datetime.datetime.today() - datetime.timedelta(days=365),
            end_date: datetime.date = datetime.datetime.today()
        ):
        self.engine = create_engine(db_url)

        # --- Load data from PostgreSQL ---
        self.t_price = pl.DataFrame()
        self._set_prices_in_range(start_date, end_date)
        self.t_fund = pl.read_database("SELECT * FROM stockmarket.fund", self.engine).with_columns(self.FUND_COLS)
        self.t_exp = pl.read_parquet(Path("data/t_exp.parquet"))

        self.set_ret_vol_corr(self.names())

    def names(self):
        names = (
            self.t_fund
            .select(["id", "name", "yahoo"])
            .join(self.t_price, left_on="id", right_on="fund_id", how="inner")
            .select("name")
        )
        return names["name"].to_list()
    
    def _set_prices_in_range(self, start_date: datetime.date, end_date: datetime.date):
        query = f"""
        SELECT *
        FROM stockmarket.stock_price
        WHERE date BETWEEN '{start_date}' AND '{end_date}'
        """
        self.t_price = pl.read_database(query, self.engine).select(self.PRICE_COLS)
    
    def set_dataframes_in_range(self, start_date: datetime.date, end_date: datetime.date):
        self._set_prices_in_range(start_date, end_date)

    def _setup_session(self) -> requests.Session:
        """
        Initialize and configure an HTTP session for fetching data from Yahoo Finance.

        This method sets up a requests session, applying a proxy configuration if the
        YFIN_PROXY environment variable is set. If the proxy is set, it configures the
        session to use this proxy for HTTP and HTTPS requests. Additionally, it
        configures the session to use the appropriate SSL certification based
        on the certifi library's default location.

        Returns:
            requests.Session: A configured requests.Session object ready for use in data
            fetching, with or without proxy settings applied.
        """
        session = requests.Session()
        yfin_proxy = os.getenv("YFIN_PROXY")
        if yfin_proxy:
            logger.debug(f"Using proxy: {yfin_proxy}")
            session.proxies.update({"http": yfin_proxy, "https": yfin_proxy})
            session.verify = certifi.where()
        else:
            logger.debug("Not using proxy")
        return session

    def _download_data(self, session: requests.Session, f_row: dict) -> pl.DataFrame:
        logger.info(f"Updating {f_row['name']} from {f_row['start_date']}")
        yf_ticker = yf.Ticker(ticker=f_row["yahoo"], session=session)
        ts = yf_ticker.history(start=f_row["start_date"], interval="1d")
        if len(ts) == 0:
            logger.debug(f"No data for {f_row['name']}")
            return None
        new_prices = pl.DataFrame(
            {"fund_id": f_row["id"], "date": list(ts.index.date), "price": ts["Close"]}
        ).with_columns(self.PRICE_COLS)
        return new_prices

    def update_from_yahoo(self, callback=None) -> None:
        """Update time series for all tickers from yahoo finance"""
        session = self._setup_session()

        tbl = self.last_update().with_columns(
            (
                pl.col("max_date").fill_null(date(2022, 12, 31)) + pl.duration(days=1)
            ).alias("start_date")
        )
        is_updated: bool = False
        for i, f_row in enumerate(tbl.rows(named=True)):
            new_prices = self._download_data(session, f_row)
            if new_prices is not None:
                self.t_price = pl.concat([self.t_price, new_prices])
                is_updated = True
            if callback:
                progress = (i + 1) / len(tbl)
                callback(progress)

        # Save the data
        if is_updated:
            logger.info(f"Saving data to {self.price_tbl}")
            with self.lock:
                self.t_price.write_parquet(self.price_tbl)

    def set_ret_vol_corr(self, names: list) -> tuple:
        """Calculate and set vol, corr and exp_returns given list of 'names'

        Returns
        -------
        ret_vol:pl.DataFrame(name, ret, vol)
        corr: pl.DataFrame(name, correlations)
        """
        daily_rets = self.get_daily_rets(names=names).select(cs.by_dtype(pl.Float64))
        vols = daily_rets.select(pl.all().std().mul(np.sqrt(252)).round(5)).transpose(
            include_header=True, header_name="name", column_names=["vol"]
        )
        self.ret_vol = self.t_fund.select(pl.col("name", "long_name", "exp_ret")).join(
            vols, on="name"
        )
        corr = daily_rets.drop_nulls().corr().select(pl.all().round(3))
        self.corr = corr.insert_column(0, pl.Series("name", corr.columns))
        

    def get_vol(self) -> np.array:
        return self.ret_vol["vol"].to_numpy()

    def get_ret(self) -> np.array:
        return self.ret_vol["exp_ret"].to_numpy()

    def get_covar(self) -> np.array:
        """Calculate covariance matrix"""
        logger.debug("Calculating covariance matrix")
        vol = np.diag(self.get_vol())
        corr = self.corr.select(cs.exclude("name")).to_numpy()
        cov = vol @ corr @ vol
        return cov

    def get_min_max_ret(self):
        """Return min and max expected return"""
        r_min, r_max = self.ret_vol.select(
            pl.col("exp_ret").min().alias("r_min"),
            pl.col("exp_ret").max().alias("r_max"),
        ).rows()[0]
        return r_min, r_max

    def names(self) -> list[str]:
        """Get list of all names"""
        return self.t_fund["name"].to_list()

    def last_update(self) -> pl.DataFrame:
        tbl = self.t_fund.select("id", "name", "yahoo").join(
            self.t_price.group_by("fund_id").agg(
                pl.col("date").min().alias("min_date"),
                pl.col("date").max().alias("max_date"),
            ),
            how="left",
            left_on="id",
            right_on="fund_id",
        )
        return tbl

    def get_daily_rets(self, names: list) -> pl.DataFrame:
        """get wide dataframe with daily returns"""
        nav_data = (
            self.t_price.join(
                self.t_fund.select(pl.col("id", "name")),
                left_on="fund_id",
                right_on="id",
                how="inner"
            )
            .filter(pl.col("name").is_in(names))
            .group_by(["date", "name"])
            .agg(pl.col("price").mean())  # or .last(), depending on your use case
            .pivot(index="date", columns="name", values="price")
            .sort("date")
            .fill_null(strategy="forward")
        )
        daily_rets = nav_data.with_columns(cs.by_dtype(pl.Float64).pct_change())
        return daily_rets

    def get_cumulative_rets_and_dd(self, name: str) -> pl.DataFrame:
        """Return time series with cumulative returns and draw-down for single security"""
        df: pl.DataFrame = (
            self.get_daily_rets(names=[name])
            .fill_null(0)
            .with_columns(pl.col(name).add(1).cum_prod().sub(1))
            .with_columns(pl.col(name).add(1).cum_max().alias("prev_peaks"))
            .with_columns(
                pl.col(name)
                .add(1)
                .sub(pl.col("prev_peaks"))
                .truediv(pl.col("prev_peaks"))
                .alias("DrawDown")
            )
            .select(["date", name, "DrawDown"])
        )
        return df

    def get_cumulative_rets_with_OPT(self, names: list, w: np.array) -> pl.DataFrame:
        """Return long dataframe with cumulative returns for each ticker
        and for optimal porfolio defined by weights array 'w'
        NOTE: the start date is fixed ot 30th of March
        """
        # Cumulative returns chart
        start_dt: date = date(2023, 3, 30)
        # daily returns including optimal portfolio in wide format
        r_cum = (
            (
                self.get_daily_rets(names=names)
                .filter(pl.col("date") >= start_dt)
                .with_columns(
                    pl.sum_horizontal(
                        [pl.col(col) * wgt for col, wgt in zip(names, w)]
                    ).alias("OPTIMAL")
                )
                .fill_null(0)
            )
            .with_columns(cs.by_dtype(pl.Float64).add(1).cum_prod().sub(1))
            .melt(id_vars="date", variable_name="name", value_name="return")
            # set start point to 0%
            .with_columns(
                pl.when(pl.col("date") == pl.col("date").min())
                .then(0)
                .otherwise(pl.col("return"))
                .alias("return")
            )
        )
        return r_cum

    def get_monthly_perf(self, name: str) -> pl.DataFrame:
        """
        Retrieves the monthly performance as a DataFrame with years in the rows,
        months in the columns, and Year-to-Date (YTD) returns in the last column.

        Parameters:
            name (str): The name of the asset for which to calculate performance.

        Returns:
            pl.DataFrame: A DataFrame with perf metrics organized by month and year.
        """
        # Get daily returns for the specified name
        d_rets: pl.DataFrame = self.get_daily_rets(names=[name])

        # Calculate monthly returns
        m_rets: pl.DataFrame = (
            d_rets.group_by(
                [
                    pl.col("date").dt.year().alias("Year"),
                    pl.col("date").dt.month().alias("Month"),
                ]
            )
            .agg((pl.col(name).add(1).product() - 1).alias("ret"))
            .sort(["Year", "Month"])
        )

        # Calculate Year-to-Date returns
        y_rets: pl.DataFrame = m_rets.group_by("Year").agg(
            (pl.col("ret").add(1).product() - 1).alias("YTD")
        )

        # Pivot table to transform data for easier year/month viewing
        m_tbl: pl.DataFrame = (
            m_rets.pivot(values="ret", index="Year", columns="Month")
            .sort("Year")
            .select(["Year"] + [str(i) for i in range(1, 13)])
        )

        # Join the YTD data
        m_tbl = m_tbl.join(y_rets, on="Year")

        # Rename columns from month numbers to month abbreviations
        month_map = {str(i): calendar.month_abbr[i] for i in range(1, 13)}
        m_tbl = m_tbl.rename(month_map)

        return m_tbl

    def get_fund_exposures(self, name: str) -> pl.DataFrame:
        """Get fund exposures
        Params
        ------
        name: str
            fund name

        Returns
        -------
        df: pl.DataFrame (m_rating, ticker, mv_pct)
        """
        df = (
            self.t_exp.join(self.t_fund, on="portf")
            .filter(pl.col("name") == name)
            .select(["name", "date", "m_rating", "ticker", "mv_pct"])
            .with_columns(pl.col("m_rating").fill_null("NR"))
        )
        return df
    
    def detect_zscore_anomalies(self, name, threshold=3.0):
        df = (
            self.t_price.join(
                self.t_fund,
                left_on="fund_id",
                right_on="id",
                how="inner"
            )
            .filter(pl.col("name") == name)
            .sort("date")
            .fill_null(strategy="forward")
        )

        df = df.with_columns(
            (pl.col("price") - pl.col("price").mean() / pl.col("price").std()).alias("z_score")
        )

        anomalies = df["z_score"].abs() > threshold
        return df, anomalies