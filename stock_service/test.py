import streamlit as st
import pandas as pd
import altair as alt
import plotly.express as px
import plotly.graph_objects as go
import scipy.optimize as sco
from scipy import stats


# Page config 
st.set_page_config(
    page_title="Stock Optimization Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded")

alt.themes.enable("dark")

# # 1. Định nghĩa dữ liệu theo cột 
# data = {
#     'states': ['Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 
#                'Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California'],
#     'states_code': ['AL', 'AK', 'AZ', 'AR', 'CA', 'AL', 'AK', 'AZ', 'AR', 'CA'],
#     'id': [1, 2, 4, 5, 6, 1, 2, 4, 5, 6],
#     'year': [2010, 2010, 2010, 2010, 2010, 2011, 2011, 2011, 2011, 2011], 
#     'population': [4785437, 713910, 6407172, 2921964, 37319502, # 2010
#                    4800000, 720000, 6500000, 2950000, 38000000] # 2011 (Dữ liệu giả)
# }
# # 2. Tạo DataFrame từ dữ liệu
# df_reshaped = pd.DataFrame(data)

# # Add sidebar
# with st.sidebar:
#     st.title('📈 US Population Dashboard')
    
#     year_list = list(df_reshaped.year.unique())[::-1]
    
#     selected_year = st.selectbox('Select a year', year_list, index=0)
#     df_selected_year = df_reshaped[df_reshaped.year == selected_year]
#     df_selected_year_sorted = df_selected_year.sort_values(by="population", ascending=False)

#     color_theme_list = ['blues', 'cividis', 'greens', 'inferno', 'magma', 'plasma', 'reds', 'rainbow', 'turbo', 'viridis']
#     selected_color_theme = st.selectbox('Select a color theme', color_theme_list)


# # Charts
# def make_heatmap(input_df, input_y, input_x, input_color, input_color_theme):
#     heatmap = alt.Chart(input_df).mark_rect().encode(
#             y=alt.Y(f'{input_y}:O', axis=alt.Axis(title="Year", titleFontSize=18, titlePadding=15, titleFontWeight=900, labelAngle=0)),
#             x=alt.X(f'{input_x}:O', axis=alt.Axis(title="", titleFontSize=18, titlePadding=15, titleFontWeight=900)),
#             color=alt.Color(f'max({input_color}):Q',
#                              legend=None,
#                              scale=alt.Scale(scheme=input_color_theme)),
#             stroke=alt.value('black'),
#             strokeWidth=alt.value(0.25),
#         ).properties(width=900
#         ).configure_axis(
#         labelFontSize=12,
#         titleFontSize=12
#         ) 
#     # height=300
#     return heatmap

# def make_choropleth(input_df, input_id, input_column, input_color_theme):
#     choropleth = px.choropleth(input_df, locations=input_id, color=input_column, locationmode="USA-states",
#                                color_continuous_scale=input_color_theme,
#                                range_color=(0, max(df_selected_year.population)),
#                                scope="usa",
#                                labels={'population':'Population'}
#                               )
#     choropleth.update_layout(
#         template='plotly_dark',
#         plot_bgcolor='rgba(0, 0, 0, 0)',
#         paper_bgcolor='rgba(0, 0, 0, 0)',
#         margin=dict(l=0, r=0, t=0, b=0),
#         height=350
#     )
#     return choropleth

# def calculate_population_difference(input_df, input_year):
#   selected_year_data = input_df[input_df['year'] == input_year].reset_index()
#   previous_year_data = input_df[input_df['year'] == input_year - 1].reset_index()
#   selected_year_data['population_difference'] = selected_year_data.population.sub(previous_year_data.population, fill_value=0)
#   return pd.concat([selected_year_data.states, selected_year_data.id, selected_year_data.population, selected_year_data.population_difference], axis=1).sort_values(by="population_difference", ascending=False)

# def make_donut(input_response, input_text, input_color):
#   if input_color == 'blue':
#       chart_color = ['#29b5e8', '#155F7A']
#   if input_color == 'green':
#       chart_color = ['#27AE60', '#12783D']
#   if input_color == 'orange':
#       chart_color = ['#F39C12', '#875A12']
#   if input_color == 'red':
#       chart_color = ['#E74C3C', '#781F16']
    
#   source = pd.DataFrame({
#       "Topic": ['', input_text],
#       "% value": [100-input_response, input_response]
#   })
#   source_bg = pd.DataFrame({
#       "Topic": ['', input_text],
#       "% value": [100, 0]
#   })
    
#   plot = alt.Chart(source).mark_arc(innerRadius=45, cornerRadius=25).encode(
#       theta="% value",
#       color= alt.Color("Topic:N",
#                       scale=alt.Scale(
#                           #domain=['A', 'B'],
#                           domain=[input_text, ''],
#                           # range=['#29b5e8', '#155F7A']),  # 31333F
#                           range=chart_color),
#                       legend=None),
#   ).properties(width=130, height=130)
    
#   text = plot.mark_text(align='center', color="#29b5e8", font="Lato", fontSize=32, fontWeight=700, fontStyle="italic").encode(text=alt.value(f'{input_response} %'))
#   plot_bg = alt.Chart(source_bg).mark_arc(innerRadius=45, cornerRadius=20).encode(
#       theta="% value",
#       color= alt.Color("Topic:N",
#                       scale=alt.Scale(
#                           # domain=['A', 'B'],
#                           domain=[input_text, ''],
#                           range=chart_color),  # 31333F
#                       legend=None),
#   ).properties(width=130, height=130)
#   return plot_bg + plot + text

# def format_number(num):
#     if num > 1000000:
#         if not num % 1000000:
#             return f'{num // 1000000} M'
#         return f'{round(num / 1000000, 1)} M'
#     return f'{num // 1000} K'


# st.header('💰 Overview', divider='blue')
# ### App layout
# col = st.columns((1.5, 4.5, 2), gap='medium')

# with col[0]:
#     st.markdown('#### Gains/Losses')

#     df_population_difference_sorted = calculate_population_difference(df_reshaped, selected_year)

#     if selected_year > 2011:
#         first_state_name = df_population_difference_sorted.states.iloc[0]
#         first_state_population = format_number(df_population_difference_sorted.population.iloc[0])
#         first_state_delta = format_number(df_population_difference_sorted.population_difference.iloc[0])
#     else:
#         first_state_name = '-'
#         first_state_population = '-'
#         first_state_delta = ''
#     st.metric(label=first_state_name, value=first_state_population, delta=first_state_delta)

#     if selected_year > 2011:
#         last_state_name = df_population_difference_sorted.states.iloc[-1]
#         last_state_population = format_number(df_population_difference_sorted.population.iloc[-1])   
#         last_state_delta = format_number(df_population_difference_sorted.population_difference.iloc[-1])   
#     else:
#         last_state_name = '-'
#         last_state_population = '-'
#         last_state_delta = ''
#     st.metric(label=last_state_name, value=last_state_population, delta=last_state_delta)

    
#     st.markdown('#### States Migration')

#     if selected_year > 2011:
#         # Filter states with population difference > 50000
#         # df_greater_50000 = df_population_difference_sorted[df_population_difference_sorted.population_difference_absolute > 50000]
#         df_greater_50000 = df_population_difference_sorted[df_population_difference_sorted.population_difference > 50000]
#         df_less_50000 = df_population_difference_sorted[df_population_difference_sorted.population_difference < -50000]
        
#         # % of States with population difference > 50000
#         states_migration_greater = round((len(df_greater_50000)/df_population_difference_sorted.states.nunique())*100)
#         states_migration_less = round((len(df_less_50000)/df_population_difference_sorted.states.nunique())*100)
#         donut_chart_greater = make_donut(states_migration_greater, 'Inbound Migration', 'green')
#         donut_chart_less = make_donut(states_migration_less, 'Outbound Migration', 'red')
#     else:
#         states_migration_greater = 0
#         states_migration_less = 0
#         donut_chart_greater = make_donut(states_migration_greater, 'Inbound Migration', 'green')
#         donut_chart_less = make_donut(states_migration_less, 'Outbound Migration', 'red')

#     migrations_col = st.columns((0.2, 1, 0.2))
#     with migrations_col[1]:
#         st.write('Inbound')
#         st.altair_chart(donut_chart_greater)
#         st.write('Outbound')
#         st.altair_chart(donut_chart_less)

# with col[1]:
#     st.markdown('#### Total Population')
    
#     choropleth = make_choropleth(df_selected_year, 'states_code', 'population', selected_color_theme)
#     st.plotly_chart(choropleth, use_container_width=True)
    
#     heatmap = make_heatmap(df_reshaped, 'year', 'states', 'population', selected_color_theme)
#     st.altair_chart(heatmap, use_container_width=True)

# with col[2]:
#     st.markdown('#### Top States')

#     st.dataframe(df_selected_year_sorted,
#                  column_order=("states", "population"),
#                  hide_index=True,
#                 #  width=None,
#                  column_config={
#                     "states": st.column_config.TextColumn(
#                         "States",
#                     ),
#                     "population": st.column_config.ProgressColumn(
#                         "Population",
#                         format="%f",
#                         min_value=0,
#                         max_value=max(df_selected_year_sorted.population),
#                      )}
#                  )
    
#     with st.expander('About', expanded=True):
#         st.write('''
#             - Data: [U.S. Census Bureau](<https://www.census.gov/data/datasets/time-series/demo/popest/2010s-state-total.html>).
#             - :orange[**Gains/Losses**]: states with high inbound/ outbound migration for selected year
#             - :orange[**States Migration**]: percentage of states with annual inbound/ outbound migration > 50,000
#             ''')
        




import numpy as np
import pandas as pd
from pandas_datareader import data
import matplotlib.pyplot as plt

import seaborn as sns
# ignoring the warnings while executing codes
import warnings
warnings.filterwarnings('ignore')
import yfinance as yf

from datetime import datetime
from tabulate import tabulate
from plotly.io import show
from sklearn.model_selection import train_test_split

# from py import PerfMeasure, RatioMeasure, RiskMeasure
from skfolio.optimization import MeanRisk
from skfolio.preprocessing import prices_to_returns
# Color pallet and theme
import matplotlib.colors

# # Define custom colors
# "#283149"  # Dark blue
# "#404B69"  # Medium blue
# "#DBEDF3"  # Light blue
# "#DBDBDB"  # Gray
# "#FFFFFF"  # White

colors = ["#283149", "#404B69", "#DBEDF3", "#DBDBDB", "#FFFFFF"]
colors2 = ["#FFFFFF", "#DBDBDB", "#DBEDF3", "#404B69", "#283149"]
colors3 = ['#404B69', '#5CDB95', '#ED4C67', '#F7DC6F']

my_palette = sns.color_palette(["#283149", "#404B69", "#DBEDF3", "#DBDBDB", "#FFFFFF"])

cmap = matplotlib.colors.ListedColormap(colors)
cmap2 = matplotlib.colors.ListedColormap(colors2)

# selected_tickers = [
#     'AAPL', 'AMD', 'BAC', 'BBY', 'CVX',
#     'GE', 'HD', 'JNJ', 'JPM', 'KO',
#     'LLY', 'MRK', 'MSFT', 'PEP', 'PFE',
#     'PG', 'UNH', 'WMT', 'XOM'
# ]

# # Define the start date as '2020-01-01'
# start_date = '2020-01-01'

# # Get the current date as the end date
# end_date = datetime.now().strftime('%Y-%m-%d')

# # Retrieve data from Yahoo Finance for each stock symbol
# stock_data = {}
# for symbol in selected_tickers:
#     try:
#         stock_data[symbol] = yf.download(symbol, start=start_date, end=end_date, auto_adjust=False, multi_level_index=False)
#         print(f"Data successfully retrieved for {symbol}.")
#     except Exception as e:
#         print(f"Error fetching data for {symbol}: {e}")

# # Print the first few rows of the data for each stock
# for symbol, data in stock_data.items():
#     print(f"Stock Symbol: {symbol}")
#     print(data.tail(2))
#     print()

# # Concatenate 'Close' prices from each DataFrame into a single DataFrame
# close_prices = pd.concat([data['Adj Close'] for data in stock_data.values()], axis=1)
# close_prices.columns = selected_tickers  # Set column names as selected tickers

# # Print the first few rows of the new DataFrame
# print("Close Prices:")
# print(close_prices.head())

# Calculate missing values for each column
# missing_value_counts = close_prices.isna().sum().to_frame().T

# # Visualize the variance
# log_returns = np.log(1 + close_prices.pct_change())
# var = log_returns.var()
def visualize_variance_bar_plot(
    input_series: pd.Series, 
    title: str = 'Variance of Log Returns for Each Symbol', 
    color_bar: str = '#404B69', 
    figure_size: tuple = (10, 6)
):
    
    # 1. Tạo đối tượng Figure và Axes (cần thiết khi sử dụng Matplotlib trong Streamlit)
    fig, ax = plt.subplots(figsize=figure_size)
    
    # 2. Tạo biểu đồ cột
    ax.bar(
        input_series.index, 
        input_series.values, 
        color=color_bar
    )
    
    # 3. Thiết lập tiêu đề và nhãn
    ax.set_title(title, fontsize=16)
    ax.set_xlabel('Stock Symbol', fontsize=12)
    ax.set_ylabel('Variance', fontsize=12)
    
    # 4. Xoay nhãn trục X và điều chỉnh layout
    plt.xticks(rotation=45, ha='right') # Đảm bảo xoay nhãn và căn chỉnh phải
    plt.tight_layout() 
    
    # 5. Trả về đối tượng Figure
    return fig


# Visualize the volatility 
def visualize_annualized_volatility(
    input_variance_series: pd.Series, 
    trading_days: int = 250, 
    title: str = 'Annualized Volatility for Each Symbol', 
    color_bar: str = '#404B69', 
    figure_size: tuple = (10, 6)
):

    
    # 1. Tính toán Độ biến động hàng năm
    # Công thức: sqrt(variance * trading_days)
    volatility_values = np.sqrt(input_variance_series * trading_days)
    
    # 2. Tạo đối tượng Figure và Axes
    fig, ax = plt.subplots(figsize=figure_size)
    
    # 3. Tạo biểu đồ cột
    ax.bar(
        volatility_values.index, 
        volatility_values.values, 
        color=color_bar
    )
    
    # 4. Thiết lập tiêu đề và nhãn
    ax.set_title(title, fontsize=16)
    ax.set_xlabel('Stock Symbol', fontsize=12)
    ax.set_ylabel('Volatility (Annualized)', fontsize=12)
    
    # 5. Xoay nhãn trục X và thêm lưới
    plt.xticks(rotation=45, ha='right')
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout() 
    
    # 6. Trả về đối tượng Figure
    return fig

# Correlation matrix


# correlation_matrix = log_returns.corr()


def visualize_correlation_heatmap(
    correlation_matrix: pd.DataFrame, 
    title: str = 'Correlation Heatmap', 
    color_map: str = 'coolwarm', 
    figure_size: tuple = (10, 8),
    annot_color: str = 'black' # Màu chữ chú thích
):

    
    # 1. Tạo đối tượng Figure và Axes
    fig, ax = plt.subplots(figsize=figure_size)
    
    # 2. Tạo Heatmap sử dụng imshow
    # imshow được sử dụng thay vì seaborn.heatmap để dễ dàng thêm chú thích thủ công
    im = ax.imshow(
        correlation_matrix.values, 
        cmap=color_map, 
        interpolation='nearest'
    )
    
    # 3. Thêm chú thích (annotations) thủ công
    for i in range(len(correlation_matrix)):
        for j in range(len(correlation_matrix)):
            # Lấy giá trị tương quan
            value = correlation_matrix.iloc[i, j]
            
            # Tùy chỉnh màu chữ dựa trên giá trị để đảm bảo khả năng đọc
            # Nếu giá trị gần 1 hoặc -1 (màu đậm), dùng chữ trắng. Ngược lại dùng chữ đen.
            text_color = 'white' if abs(value) > 0.6 else annot_color
            
            ax.text(
                j, i, 
                f"{value:.2f}", 
                ha='center', 
                va='center', 
                color=text_color,
                fontsize=10 # Giảm cỡ chữ để tránh chồng lấn
            )

    # 4. Thiết lập thanh màu (Color Bar)
    plt.colorbar(im, ax=ax, label='Correlation')

    # 5. Thiết lập tiêu đề và nhãn trục
    ax.set_title(title, fontsize=16)
    
    # Đặt nhãn trục X và Y là tên cột của ma trận tương quan
    ax.set_xticks(range(len(correlation_matrix.columns)))
    ax.set_yticks(range(len(correlation_matrix.columns)))
    
    ax.set_xticklabels(correlation_matrix.columns, rotation=45, ha='right')
    ax.set_yticklabels(correlation_matrix.columns)
    
    plt.tight_layout() # Điều chỉnh layout
    
    # 6. Trả về đối tượng Figure
    return fig

### Expected return và portfolio variance (HÀNG NGÀY)
# Define the number of equities
# num_equities = 19

# # Calculate equal weights
# equal_weights = np.full(num_equities, 1 / num_equities)


# # Calculate expected return for each equity
# expected_returns = log_returns.mean()

# # Calculate portfolio expected return
# portfolio_expected_return = np.dot(expected_returns, equal_weights)
# portfolio_expected_return = f"{portfolio_expected_return * 100:.{4}f} %"

# ## Variance of a Portfolio 
# # Calculate portfolio variance
# covariance_matrix = log_returns.cov()

# portfolio_variance = (covariance_matrix.mul(equal_weights, axis=0)
#                                       .mul(equal_weights, axis=1)
#                                       .sum()
#                                       .sum()).item() 
# portfolio_variance = f"{portfolio_variance:.{6}f}"
def display_portfolio_summary_metrics_daily(results_dict):
    daily_ret = results_dict['portfolio_expected_return']
    daily_var = results_dict['portfolio_variance']
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Expected Return (Daily)", f"{daily_ret * 100:.4f}%")
    with col2:
        st.metric("Portfolio Variance (Daily)", f"{daily_var:.6f}")



### Expected return và portfolio variance (HÀNG NĂM)
# Yearly returns for individual companies
# yearly_returns = close_prices.resample('Y').last().pct_change()
# ind_er = yearly_returns.mean()

# # Calculate expected return for each equity
# yr_expected_returns = yearly_returns.mean()

# # Calculate portfolio expected return yearly
# yr_portfolio_expected_return = np.dot(yr_expected_returns, equal_weights)
# yr_portfolio_expected_return = f"{yr_portfolio_expected_return * 100:.{4}f} %"

# # Calculate portfolio variance yearly
# yearly_covariance_matrix = yearly_returns.cov()

# yr_portfolio_variance = (yearly_covariance_matrix.mul(equal_weights, axis=0)
#                                       .mul(equal_weights, axis=1)
#                                       .sum()
#                                       .sum()).item() 
# yr_portfolio_variance = f"{yr_portfolio_variance:.{6}f}"

def display_portfolio_summary_metrics_yearly(results_dict):
    yearly_ret = results_dict['yr_portfolio_expected_return']
    yearly_var = results_dict['yr_portfolio_variance']
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Expected Return (Yearly)", f"{yearly_ret * 100:.4f}%")
    with col2:
        st.metric("Portfolio Variance (Yearly)", f"{yearly_var:.6f}")


# =======================
# 📈 Dynamic Computation Function
# =======================
def compute_portfolio_metrics(selected_tickers, start_date, end_date):
    
    # Thiết lập tham số chung
    TRADING_DAYS = 250
    rf = 0.01  # Tỷ lệ phi rủi ro (Risk-Free Rate)

    # 1️⃣ Lấy dữ liệu
    stock_data = {}
    for symbol in selected_tickers:
        try:
            data = yf.download(symbol, start=start_date, end=end_date, auto_adjust=False, multi_level_index=False)
            if not data.empty:
                 stock_data[symbol] = data
        except Exception as e:
            # Ghi nhật ký lỗi, nhưng không làm crash chương trình
            print(f"Lỗi khi tải dữ liệu cho {symbol}: {e}")

    # ------------------------------------------------------------------------
    # 🔥 KIỂM TRA ĐIỀU KIỆN RỖNG ĐẦU TIÊN
    # ------------------------------------------------------------------------
    if not stock_data:
        # Tạo Series/DataFrame rỗng an toàn
        return {}, {
            "close_prices": pd.DataFrame(), "portfolio_expected_return": 0, "portfolio_variance": 0,
            "yr_portfolio_expected_return": 0, "yr_portfolio_variance": 0,
            "var_series": pd.Series(), "correlation_matrix": pd.DataFrame(),
            "ind_er": pd.Series(), "covariance_matrix": pd.DataFrame(),
            "portfolios": pd.DataFrame(), "min_vol_port": pd.Series(dtype='float64'),
            "optimal_risky_port": pd.Series(dtype='float64'), "rf": rf
        }


    # 2️⃣ Ghép dữ liệu hợp lệ (Dùng cho tính toán)
    # Tên cột sẽ là MultiIndex: ('Adj Close', 'AAPL'), ('Adj Close', 'AMD'), ...
    close_prices = pd.concat(stock_data, axis=1)
    
    # 🔥 SỬA LỖI VALUEERROR: Đảm bảo chỉ lấy 'Adj Close' và tên cột là Ticker
    try:
        # Lấy cột 'Adj Close' từ cấp MultiIndex level 1
        # Sử dụng .drop_duplicates() an toàn hơn khi xử lý tên cột.
        close_prices = close_prices.xs('Adj Close', axis=1, level=1) 
        
        # Gán tên cột bằng keys thực tế của dữ liệu (đã được lọc các mã lỗi)
        # Sắp xếp lại để khớp với thứ tự trong close_prices
        tickers_actual = [symbol for symbol in selected_tickers if symbol in close_prices.columns]
        close_prices = close_prices[tickers_actual]
        close_prices.columns = tickers_actual
        
    except KeyError:
        # Xử lý nếu 'Adj Close' không tồn tại (rất hiếm khi dùng yfinance)
        print("Cột 'Adj Close' không tồn tại. Đang cố gắng sử dụng cột 'Close'.")
        try:
            close_prices = close_prices.xs('Close', axis=1, level=1)
            tickers_actual = [symbol for symbol in selected_tickers if symbol in close_prices.columns]
            close_prices = close_prices[tickers_actual]
            close_prices.columns = tickers_actual
        except Exception:
             # Nếu không thể xử lý cột, coi như lỗi và trả về rỗng
            return stock_data, {
                "close_prices": pd.DataFrame(), "portfolio_expected_return": 0, "portfolio_variance": 0,
                "yr_portfolio_expected_return": 0, "yr_portfolio_variance": 0,
                "var_series": pd.Series(), "correlation_matrix": pd.DataFrame(),
                "ind_er": pd.Series(), "covariance_matrix": pd.DataFrame(),
                "portfolios": pd.DataFrame(), "min_vol_port": pd.Series(dtype='float64'),
                "optimal_risky_port": pd.Series(dtype='float64'), "rf": rf
            }

    # 3️⃣ Log Returns
    log_returns = np.log(1 + close_prices.pct_change()).dropna()

    # ------------------------------------------------------------------------
    # 🔥 KIỂM TRA SỰ CẦN THIẾT CỦA CÁC BƯỚC TÍNH TOÁN
    # ------------------------------------------------------------------------
    if log_returns.shape[0] < 2: 
        print("Không đủ dữ liệu cho các tính toán nâng cao (ít hơn 2 ngày giao dịch).")
        # Trả về metrics cơ bản
        return stock_data, {
            "close_prices": close_prices, "portfolio_expected_return": 0, "portfolio_variance": 0,
            "yr_portfolio_expected_return": 0, "yr_portfolio_variance": 0,
            "var_series": pd.Series(), "correlation_matrix": pd.DataFrame(),
            "ind_er": pd.Series(), "covariance_matrix": pd.DataFrame(),
            "portfolios": pd.DataFrame(), "min_vol_port": pd.Series(dtype='float64'),
            "optimal_risky_port": pd.Series(dtype='float64'), "rf": rf
        }

    # 4️⃣ Covariance & Correlation
    covariance_matrix = log_returns.cov()
    correlation_matrix = log_returns.corr()

    # 5️⃣ Daily Portfolio Metrics (Equal Weights)
    n = len(tickers_actual) # Dùng số lượng mã thực tế
    weights = np.full(n, 1 / n)
    expected_returns = log_returns.mean()
    portfolio_expected_return = np.dot(expected_returns, weights)
    portfolio_variance = (covariance_matrix.mul(weights, axis=0).mul(weights, axis=1).sum().sum())

    # 6️⃣ Yearly Portfolio Metrics
    yearly_returns = close_prices.resample('Y').last().pct_change().dropna()

    # ------------------------------------------------------------------------
    # 🔥 KIỂM TRA DỮ LIỆU HÀNG NĂM (QUAN TRỌNG CHO EF)
    # ------------------------------------------------------------------------
    # Nếu start_date=2024-01-01, yearly_returns chỉ có 1 hàng (pct_change() tạo 1 hàng NaN, dropna() xóa nó)
    if yearly_returns.shape[0] < 2:
        print("Không đủ dữ liệu hàng năm (ít hơn 2 năm) cho EF. Bỏ qua EF.")
        empty_port_series = pd.Series([0, 0], index=['Volatility', 'Returns'], dtype='float64')
        # Trả về các metrics đã tính mà không có EF
        return stock_data, {
            "close_prices": close_prices, "log_returns": log_returns, "covariance_matrix": covariance_matrix,
            "correlation_matrix": correlation_matrix, "var_series": log_returns.var(),
            "volatility_series": np.sqrt(log_returns.var() * TRADING_DAYS),
            "portfolio_expected_return": portfolio_expected_return, "portfolio_variance": portfolio_variance,
            "yr_portfolio_expected_return": 0, "yr_portfolio_variance": 0,
            "ind_er": pd.Series(dtype='float64'), "yearly_cov": pd.DataFrame(),
            "portfolios": pd.DataFrame(), "min_vol_port": empty_port_series,
            "optimal_risky_port": empty_port_series, "rf": rf
        }
        
    yearly_cov = yearly_returns.cov()
    ind_er = yearly_returns.mean() 
    yr_expected_returns = ind_er 
    yr_portfolio_expected_return = np.dot(yr_expected_returns, weights)
    yr_portfolio_variance = (yearly_cov.mul(weights, axis=0).mul(weights, axis=1).sum().sum())

    # 7️⃣ Variance & Volatility
    var_series = log_returns.var()
    volatility_series = np.sqrt(var_series * TRADING_DAYS)
    
    
    # ------------------------------------------------------------------------
    # 🔥 BƯỚC 8 & 9: TÍNH TOÁN VÀ TÌM DANH MỤC TỐI ƯU
    # ------------------------------------------------------------------------
    p_ret = []
    p_vol = []
    p_weights = []
    num_assets = n
    num_portfolios = 10000 
    
    # Chạy mô phỏng
    for _ in range(num_portfolios):
        weights = np.random.random(num_assets)
        weights /= np.sum(weights)  
        p_weights.append(weights)
        returns = np.dot(weights, ind_er) 
        p_ret.append(returns)
        var = yearly_cov.mul(weights, axis=0).mul(weights, axis=1).sum().sum()
        sd = np.sqrt(var)  
        p_vol.append(sd)

    data = {'Returns': p_ret, 'Volatility': p_vol}
    for counter, symbol in enumerate(close_prices.columns.tolist()):
        data[symbol + ' weight'] = [w[counter] for w in p_weights]

    portfolios = pd.DataFrame(data)
    
    # Xử lý trường hợp portfolios rỗng (rất khó xảy ra ở đây)
    safe_empty_series = pd.Series(index=portfolios.columns).fillna(0)
    
    if portfolios.empty:
        min_vol_port = safe_empty_series
        optimal_risky_port = safe_empty_series
    else:
        # 9.1. Danh mục rủi ro tối thiểu
        min_vol_port = portfolios.iloc[portfolios['Volatility'].idxmin()]
        
        # 9.2. Danh mục Risky tối ưu (Max Sharpe Ratio)
        sharpe_ratio_series = (portfolios['Returns'] - rf) / portfolios['Volatility']
        
        if sharpe_ratio_series.isnull().all() or sharpe_ratio_series.max() == -np.inf:
            optimal_risky_port = min_vol_port 
        else:
            optimal_risky_port = portfolios.iloc[sharpe_ratio_series.idxmax()]


    # ------------------------------------------------------------------------
    # BƯỚC 10: TRẢ VỀ TẤT CẢ KẾT QUẢ CẦN THIẾT
    # ------------------------------------------------------------------------
    results =  {
        "close_prices": close_prices, "log_returns": log_returns, "covariance_matrix": covariance_matrix,
        "correlation_matrix": correlation_matrix, "var_series": var_series, "volatility_series": volatility_series,
        "portfolio_expected_return": portfolio_expected_return, "portfolio_variance": portfolio_variance,
        "yr_portfolio_expected_return": yr_portfolio_expected_return, "yr_portfolio_variance": yr_portfolio_variance,
        
        "ind_er": ind_er, "yearly_cov": yearly_cov, 
        "portfolios": portfolios, "min_vol_port": min_vol_port,
        "optimal_risky_port": optimal_risky_port, "rf": rf 
    }

    return stock_data, results

# =======================
# 📊 Sidebar Filters
# =======================
st.sidebar.header("⚙️ Dashboard Filters")

all_tickers = [
    'AAPL', 'AMD', 'BAC', 'BBY', 'CVX',
    'GE', 'HD', 'JNJ', 'JPM', 'KO',
    'LLY', 'MRK', 'MSFT', 'PEP', 'PFE',
    'PG', 'UNH', 'WMT', 'XOM'
]

selected_tickers = st.sidebar.multiselect(
    "Select Stocks",
    options=all_tickers,
    default=['AAPL', 'AMD', 'BAC', 'BBY', 'CVX',
    'GE', 'HD', 'JNJ', 'JPM', 'KO',
    'LLY', 'MRK', 'MSFT', 'PEP', 'PFE',
    'PG', 'UNH', 'WMT', 'XOM']
)

start_date = st.sidebar.date_input("Start Date", pd.to_datetime("2020-01-01"))
end_date = st.sidebar.date_input("End Date", datetime.now())
# print('stock_data', stock_data)


# CODE CẬP NHẬT DỮ LIỆU
if selected_tickers:
    # 1. Gọi hàm và nhận kết quả
    stock_data, calculated_results = compute_portfolio_metrics(selected_tickers, start_date, end_date)
    
    # 2. Gán biến global để các hàm visualize có thể sử dụng
    results = calculated_results
    
    # Gán các biến cần thiết (để thay thế các biến tĩnh đã bị xóa)
    log_returns = results['log_returns']
    var_series = results['var_series']
    volatility_series = results['volatility_series']
    correlation_matrix = results['correlation_matrix']
    
    # Các biến cho Efficient Frontier
    portfolios = results["portfolios"]
    ind_er = results["ind_er"]
    yearly_cov = results["yearly_cov"]
    close_prices = results["close_prices"]
    rf = results["rf"]
    min_vol_port = results["min_vol_port"]
    optimal_risky_port = results["optimal_risky_port"]
    
else:
    st.error("Vui lòng chọn ít nhất một mã cổ phiếu.")
    st.stop()

# =======================
# 📊 Visualization Functions
# =======================
def visualize_variance_bar_plot(input_series, title='Variance of Log Returns for Each Symbol', color_bar='#404B69', figure_size=(10,6)):
    fig, ax = plt.subplots(figsize=figure_size)
    ax.bar(input_series.index, input_series.values, color=color_bar)
    ax.set_title(title, fontsize=16)
    ax.set_xlabel('Stock Symbol')
    ax.set_ylabel('Variance')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    return fig

def visualize_annualized_volatility(input_variance_series, trading_days=250, title='Annualized Volatility for Each Symbol', color_bar='#404B69', figure_size=(10,6)):
    volatility_values = np.sqrt(input_variance_series * trading_days)
    fig, ax = plt.subplots(figsize=figure_size)
    ax.bar(volatility_values.index, volatility_values.values, color=color_bar)
    ax.set_title(title, fontsize=16)
    ax.set_xlabel('Stock Symbol')
    ax.set_ylabel('Volatility (Annualized)')
    plt.xticks(rotation=45, ha='right')
    ax.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    return fig

def visualize_correlation_heatmap(correlation_matrix, title='Correlation Heatmap', color_map='coolwarm', figure_size=(10,8), annot_color='black'):
    fig, ax = plt.subplots(figsize=figure_size)
    im = ax.imshow(correlation_matrix.values, cmap=color_map, interpolation='nearest')
    for i in range(len(correlation_matrix)):
        for j in range(len(correlation_matrix)):
            value = correlation_matrix.iloc[i, j]
            text_color = 'white' if abs(value) > 0.6 else annot_color
            ax.text(j, i, f"{value:.2f}", ha='center', va='center', color=text_color, fontsize=9)
    plt.colorbar(im, ax=ax, label='Correlation')
    ax.set_title(title, fontsize=16)
    ax.set_xticks(range(len(correlation_matrix.columns)))
    ax.set_yticks(range(len(correlation_matrix.columns)))
    ax.set_xticklabels(correlation_matrix.columns, rotation=45, ha='right')
    ax.set_yticklabels(correlation_matrix.columns)
    plt.tight_layout()
    return fig




#####################################################################################
# ======================= SHARPE RATIO & EFFICIENT FRONTIER # =======================
# Calculate annualized standard deviation
# Độ lệch chuẩn của từng tài sản
# ann_sd = close_prices.pct_change().apply(lambda x: np.log(1+x)).std().apply(lambda x: x*np.sqrt(250))

volatility_series = results['volatility_series'] # Đây là Volatility Hàng Năm (sqrt(var_series * 250))
ann_sd = volatility_series

# Combine returns and volatility into a DataFrame
# Tập hợp dữ liệu tài sản
assets = pd.concat([ind_er, ann_sd], axis=1)
assets.columns = ['Returns', 'Volatility']

if not ind_er.empty and not yearly_cov.empty: 
    
    # Initialize lists for portfolio returns, volatility, and weights
    p_ret = []
    p_vol = []
    p_weights = []

# Thiết lập mô phỏng. Chạy 10k lần lặp, với mỗi lần, tính return, volatility và weight của từng stock
    num_assets = len(close_prices.columns)
    num_portfolios = 10000

# Generate random portfolios
    for _ in range(num_portfolios):
        weights = np.random.random(num_assets)
        weights /= np.sum(weights)  # Normalize weights to sum up to 1
        p_weights.append(weights)
        returns = np.dot(weights, ind_er)  # Portfolio returns
        p_ret.append(returns)
        # Portfolio variance
        var = yearly_cov.mul(weights, axis=0).mul(weights, axis=1).sum().sum()
        sd = np.sqrt(var)  # Daily standard deviation
        ann_sd = sd * np.sqrt(250)  # Annual standard deviation = volatility
        p_vol.append(ann_sd)

# Construct DataFrame for portfolios
    data = {'Returns': p_ret, 'Volatility': p_vol}
    for counter, symbol in enumerate(close_prices.columns.tolist()):
        data[symbol + ' weight'] = [w[counter] for w in p_weights]

    portfolios = pd.DataFrame(data)


# Rủi ro của từng stock
    min_vol_port = portfolios.iloc[portfolios['Volatility'].idxmin()]
# idxmin() gives us the minimum value in the column specified.      

# Finding the optimal portfolio

    rf = 0.01 # risk factor
    optimal_risky_port = portfolios.iloc[((portfolios['Returns']-rf)/portfolios['Volatility']).idxmax()]

else:
    # Trường hợp không đủ dữ liệu (ind_er rỗng), gán portfolios là DataFrame rỗng an toàn
    portfolios = pd.DataFrame()
    min_vol_port = pd.Series(dtype='float64')
    optimal_risky_port = pd.Series(dtype='float64')
    # Thêm thông báo nếu cần (optional)
    # st.info("⚠️ Không đủ dữ liệu hàng năm (cần ít nhất 2 năm) để tính toán mô phỏng.")

def plot_efficient_frontier_interactive(portfolios_df, min_vol_port_series, optimal_risky_port_series):
    
    # 1. Tạo cột Tỷ lệ Sharpe để hiển thị trong tooltip của Plotly
    # Giả định rf=0.01 như trong code gốc
    rf = 0.01 
    portfolios_df['Sharpe Ratio'] = (portfolios_df['Returns'] - rf) / portfolios_df['Volatility']
    
    # 2. Chuẩn bị DataFrame cho các điểm đặc biệt (dễ dàng vẽ Plotly)
    special_ports = pd.DataFrame({
        'Volatility': [min_vol_port_series['Volatility'], optimal_risky_port_series['Volatility']],
        'Returns': [min_vol_port_series['Returns'], optimal_risky_port_series['Returns']],
        'Portfolio Type': ['Minimum Volatility Portfolio', 'Optimal Risky Portfolio'],
        'Sharpe Ratio': [
            (min_vol_port_series['Returns'] - rf) / min_vol_port_series['Volatility'],
            (optimal_risky_port_series['Returns'] - rf) / optimal_risky_port_series['Volatility']
        ]
    })
    
    # 3. Tạo biểu đồ phân tán tương tác bằng Plotly Express
    fig = px.scatter(
        portfolios_df,
        x='Volatility',
        y='Returns',
        color='Sharpe Ratio', # Tô màu theo Tỷ lệ Sharpe
        hover_data={
            'Volatility': ':.4f', 
            'Returns': ':.4f', 
            'Sharpe Ratio': ':.4f'
        }, # Thông tin hiển thị khi di chuột
        title='Optimal Portfolio vs. Other Portfolios (Efficient Frontier)',
        labels={'Volatility': 'Volatility', 'Returns': 'Returns'},
        opacity=0.5
    )
    
    # 4. Thêm các điểm danh mục đặc biệt (Min Vol và Optimal)
    fig.add_scatter(
        x=special_ports['Volatility'], 
        y=special_ports['Returns'], 
        mode='markers', 
        name='Key Portfolios',
        marker=dict(
            color=special_ports['Portfolio Type'].map({'Minimum Volatility Portfolio': 'red', 'Optimal Risky Portfolio': 'green'}),
            symbol='star',
            size=15,
            line=dict(width=1, color='Black')
        ),
        hovertext=special_ports['Portfolio Type'],
        hovertemplate="<b>%{hovertext}</b><br>Volatility: %{x:.4f}<br>Returns: %{y:.4f}<br>Sharpe Ratio: %{customdata[0]:.4f}<extra></extra>",
        customdata=special_ports[['Sharpe Ratio']]
    )

    fig.update_layout(
        xaxis_title='Volatility',
        yaxis_title='Returns',
        coloraxis_colorbar=dict(title="Sharpe Ratio")
    )

    return fig

## Trực quan hoá efficient frontier theo 1 cách khác, vẽ đường efficient frontier 

TRADING_DAYS = 250 # Số ngày giao dịch trong 1 năm (bạn dùng 250 trong code cũ)

# Hàm 1: Tính hiệu suất hàng năm của danh mục (Std Dev và Returns)
def portfolio_annualised_performance(weights, mean_returns, cov_matrix):
    returns = np.sum(mean_returns * weights) 
    
    std = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights))) * np.sqrt(TRADING_DAYS)
    return std, returns

# Hàm 2: Tính Độ biến động danh mục (để tối thiểu hóa)
def portfolio_volatility(weights, mean_returns, cov_matrix):
    return portfolio_annualised_performance(weights, mean_returns, cov_matrix)[0]

# Hàm 3: Tính Tỷ lệ Sharpe Âm (để tối thiểu hóa)
def neg_sharpe_ratio(weights, mean_returns, cov_matrix, risk_free_rate):
    std, returns = portfolio_annualised_performance(weights, mean_returns, cov_matrix)
    return - (returns - risk_free_rate) / std

# Hàm tối ưu hoá sharpe ratio
def max_sharpe_ratio(mean_returns, cov_matrix, risk_free_rate):
    num_assets = len(mean_returns)
    args = (mean_returns, cov_matrix, risk_free_rate)
    
    # Ràng buộc: Tổng trọng số = 1
    constraints = ({'type': 'eq', 'fun': lambda x: np.sum(x) - 1})
    
    # Ràng buộc: 0% <= Trọng số <= 100% (Không bán khống)
    bound = (0.0, 1.0)
    bounds = tuple(bound for asset in range(num_assets))
    
    # Tối ưu hóa: Tìm giá trị tối thiểu của hàm neg_sharpe_ratio
    result = sco.minimize(neg_sharpe_ratio, num_assets * [1./num_assets,], args=args,
                        method='SLSQP', bounds=bounds, constraints=constraints)
    return result

def min_variance(mean_returns, cov_matrix):
    num_assets = len(mean_returns)
    args = (mean_returns, cov_matrix)
    
    # Ràng buộc: Tổng trọng số = 1
    constraints = ({'type': 'eq', 'fun': lambda x: np.sum(x) - 1})
    
    # Ràng buộc: 0% <= Trọng số <= 100%
    bound = (0.0, 1.0)
    bounds = tuple(bound for asset in range(num_assets))

    # Tối ưu hóa: Tìm giá trị tối thiểu của hàm portfolio_volatility
    result = sco.minimize(portfolio_volatility, num_assets * [1./num_assets,], args=args,
                        method='SLSQP', bounds=bounds, constraints=constraints)

    return result

def efficient_return(mean_returns, cov_matrix, target_return):
    num_assets = len(mean_returns)
    args = (mean_returns, cov_matrix)

    # Khởi tạo trọng số
    init_guess = num_assets * [1./num_assets,]
    
    # Ràng buộc 1: Tổng trọng số = 1
    constraints = ({'type': 'eq', 'fun': lambda x: np.sum(x) - 1},
                   # Ràng buộc 2: Lợi nhuận phải bằng lợi nhuận mục tiêu
                   {'type': 'eq', 'fun': lambda x: portfolio_annualised_performance(x, mean_returns, cov_matrix)[1] - target_return})
    
    # Ràng buộc: 0% <= Trọng số <= 100%
    bound = (0.0, 1.0)
    bounds = tuple(bound for asset in range(num_assets))

    # Tối ưu hóa: Tìm giá trị tối thiểu của rủi ro (portfolio_volatility)
    efficient_portfolio = sco.minimize(portfolio_volatility, init_guess, args=args, method='SLSQP', bounds=bounds, constraints=constraints)
    return efficient_portfolio

def efficient_frontier(mean_returns, cov_matrix, returns_range):
    efficients = []
    for ret in returns_range:
        # Lặp qua từng mức lợi nhuận mục tiêu và tìm rủi ro thấp nhất tương ứng
        efficients.append(efficient_return(mean_returns, cov_matrix, ret))
    return efficients

def display_calculated_ef_interactive(portfolios_df, mean_returns, cov_matrix, table, risk_free_rate):

    # 1. Tối ưu hóa để tìm các danh mục chính xác
    
    # Danh mục Tỷ lệ Sharpe tối đa
    max_sharpe = max_sharpe_ratio(mean_returns, cov_matrix, risk_free_rate)
    sdp, rp = portfolio_annualised_performance(max_sharpe['x'], mean_returns, cov_matrix)
    max_sharpe_allocation = pd.DataFrame(max_sharpe.x, index=table.columns, columns=['allocation'])
    
    # Danh mục Độ biến động tối thiểu
    min_vol = min_variance(mean_returns, cov_matrix)
    sdp_min, rp_min = portfolio_annualised_performance(min_vol['x'], mean_returns, cov_matrix)
    min_vol_allocation = pd.DataFrame(min_vol.x, index=table.columns, columns=['allocation'])

    # 2. Tính toán đường Biên giới Hiệu quả lý thuyết (dùng hàm efficient_frontier)
    target = np.linspace(rp_min, mean_returns.max() * 1.5, 50) # Mở rộng phạm vi lợi nhuận mục tiêu
    efficient_portfolios = efficient_frontier(mean_returns, cov_matrix, target)
    
    # Chuyển kết quả tính toán thành DataFrame cho Plotly
    calculated_ef = pd.DataFrame({
        'Volatility': [p['fun'] for p in efficient_portfolios],
        'Returns': target
    })

    # 3. Trực quan hóa
    
    # Tính Sharpe Ratio cho dữ liệu mô phỏng để tô màu
    if 'Sharpe Ratio' not in portfolios_df.columns:
        portfolios_df['Sharpe Ratio'] = (portfolios_df['Returns'] - risk_free_rate) / portfolios_df['Volatility']

    # Tạo biểu đồ phân tán (danh mục mô phỏng)
    fig = px.scatter(
        portfolios_df,
        x='Volatility',
        y='Returns',
        color='Sharpe Ratio',
        color_continuous_scale=px.colors.sequential.Viridis,
        hover_data={'Volatility': ':.4f', 'Returns': ':.4f', 'Sharpe Ratio': ':.4f'},
        title='Calculated Efficient Frontier vs. Simulated Portfolios',
        opacity=0.3,
        labels={'Volatility': 'Annualised Volatility', 'Returns': 'Annualised Returns'}
    )
    
    # Thêm đường Biên giới Hiệu quả Đã Tính toán (dạng đường nét đứt)
    fig.add_trace(go.Scatter(
        x=calculated_ef['Volatility'],
        y=calculated_ef['Returns'],
        mode='lines',
        line=dict(color='black', dash='dashdot', width=2),
        name='Calculated Efficient Frontier'
    ))

    # Thêm điểm Sharpe Ratio Tối đa (sao đỏ)
    fig.add_trace(go.Scatter(
        x=[sdp], y=[rp],
        mode='markers',
        marker=dict(color='red', symbol='star', size=15, line=dict(width=1, color='Black')),
        name='Maximum Sharpe Ratio',
        hovertext=[f'Sharpe: {((rp - risk_free_rate) / sdp):.4f}'],
        hovertemplate='<b>Max Sharpe</b><br>Volatility: %{x:.4f}<br>Returns: %{y:.4f}<br>%{hovertext}<extra></extra>'
    ))

    # Thêm điểm Độ biến động Tối thiểu (sao xanh lá)
    fig.add_trace(go.Scatter(
        x=[sdp_min], y=[rp_min],
        mode='markers',
        marker=dict(color='green', symbol='star', size=15, line=dict(width=1, color='Black')),
        name='Minimum Volatility',
        hovertext=[f'Sharpe: {((rp_min - risk_free_rate) / sdp_min):.4f}'],
        hovertemplate='<b>Min Volatility</b><br>Volatility: %{x:.4f}<br>Returns: %{y:.4f}<br>%{hovertext}<extra></extra>'
    ))

    fig.update_layout(
        xaxis_title='Annualised Volatility',
        yaxis_title='Annualised Returns',
        coloraxis_colorbar=dict(title="Sharpe Ratio"),
        
        
        legend=dict(
            orientation="h",  
            yanchor="bottom", 
            y=1.02,           
            xanchor="left",   
            x=0.01            
        )
        
    )
    
    # 4. In báo cáo (định dạng tương tự hàm trước để tránh lỗi TypeError)
    
    # Trích xuất và định dạng trọng số
    max_sharpe_weights = max_sharpe_allocation['allocation']
    min_vol_weights = min_vol_allocation['allocation']

    print("-" * 80)
    print("Maximum Sharpe Ratio Portfolio Allocation\n")
    print(f"Annualised Return: {rp:.4f}")
    print(f"Annualised Volatility: {sdp:.4f}")
    
    max_sharpe_allocation_formatted = max_sharpe_weights.apply(lambda x: f"{x*100:.2f}%")
    print("\nTrọng số Phân bổ (Weights):")
    print(max_sharpe_allocation_formatted.to_string())
    
    print("\n" + "-" * 80)
    print("Minimum Volatility Portfolio Allocation\n")
    print(f"Annualised Return: {rp_min:.4f}")
    print(f"Annualised Volatility: {sdp_min:.4f}")
    
    min_vol_allocation_formatted = min_vol_weights.apply(lambda x: f"{x*100:.2f}%")
    print("\nTrọng số Phân bổ (Weights):")
    print(min_vol_allocation_formatted.to_string())
    print("-" * 80)

    return fig

import pandas as pd
from scipy import stats
import plotly.graph_objects as go
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import DBSCAN

###### ANOMALIES DÙNG Z-SCORE
def visualize_multi_anomalies_line_chart(multi_stock_data: dict, column_name: str, z_score_threshold: float = 3.0, title: str = "Stock Prices with Combined Anomalies"):
    
    fig = go.Figure()
    anomaly_summary = {}
    
    # Kí hiệu tam giác và màu sắc cho Tooltip
    UP_ARROW = '▲' 
    DOWN_ARROW = '▼'
    
    # ----------------------------------------------------
    # BƯỚC 1: Lặp qua TỪNG mã cổ phiếu để tính toán và tổng hợp
    # ----------------------------------------------------
    for symbol, df in multi_stock_data.items():
        if not isinstance(df, pd.DataFrame) or column_name not in df.columns:
            print(f"Bỏ qua {symbol}: Dữ liệu không hợp lệ hoặc thiếu cột '{column_name}'.")
            continue
            
        df_copy = df.copy() 
        
        # --- Tính toán Z-Score ---
        df_copy['Z_Score'] = stats.zscore(df_copy[column_name])
        
        # Lọc ra các điểm bất thường
        anomalies = df_copy[abs(df_copy['Z_Score']) > z_score_threshold].copy()
        
        # --- Tổng hợp Anomalies và chuẩn bị Tooltip cải tiến ---
        for date, row in anomalies.iterrows():
            z_score = row['Z_Score']
            
            # Chọn ký hiệu và màu
            if z_score > 0:
                arrow = f'<span style="color:red;">{UP_ARROW}</span>'
                z_score_text = f'<span style="color:red;">+{z_score:.2f}</span>'
            else:
                arrow = f'<span style="color:green;">{DOWN_ARROW}</span>'
                z_score_text = f'<span style="color:green;">{z_score:.2f}</span>'
                
            # Tạo chuỗi mô tả Anomalies: AAPL (▲ +3.52)
            anomaly_desc = f"{arrow} {symbol} ({z_score_text})"
            
            date_key = date.strftime('%Y-%m-%d')
            
            if date_key not in anomaly_summary:
                anomaly_summary[date_key] = []
            anomaly_summary[date_key].append(anomaly_desc)

        # ----------------------------------------------------
        # BƯỚC 2: Trực quan hóa đường Line và điểm Anomalies
        # ----------------------------------------------------
        
        # 1. Thêm đường giá chính
        fig.add_trace(go.Scatter(
            x=df_copy.index,
            y=df_copy[column_name],
            mode='lines',
            name=symbol,
            customdata=df_copy[[column_name, 'Z_Score']].values,
            hovertemplate = 
                f'<b>{symbol}</b><br>' +
                f'Date: %{{x|%Y-%m-%d}}<br>' +
                f'{column_name}: %{{y:.2f}}<br>' +
                'Z-Score: %{customdata[1]:.2f}<extra></extra>' 
        ))
        
        # 2. Thêm các điểm bất thường (Anomalies) bằng chấm đỏ
        if not anomalies.empty:
            fig.add_trace(go.Scatter(
                x=anomalies.index,
                y=anomalies[column_name],
                mode='markers',
                name=f'Anomaly ({symbol})',
                marker=dict(color='red', size=8, symbol='circle'),
                showlegend=False, # Không hiển thị trong legend để giữ gọn
                hovertemplate = 
                    f'<b>Anomaly {symbol}</b><br>' +
                    f'Date: %{{x|%Y-%m-%d}}<br>' +
                    f'{column_name}: %{{y:.2f}}<br>' +
                    f'Z-Score: {anomalies["Z_Score"].map(lambda z: f"{z:.2f}")}<extra></extra>'
            ))


    # ----------------------------------------------------
    # BƯỚC 3: Tạo một trace "vô hình" để hiển thị Tooltip chung
    # ----------------------------------------------------
    
    if not multi_stock_data:
        return fig.update_layout(title="No data to display.")
        
    # Tạo Index chung từ tất cả các ngày
    combined_index = sorted(list(set(date for df in multi_stock_data.values() for date in df.index)))
    combined_df = pd.DataFrame(index=combined_index)
    
    # Hàm ánh xạ cho Tooltip
    def create_anomaly_tooltip(date_obj, anomalies_list):
        date_str = date_obj.strftime('%Y-%m-%d')
        tooltip = f"Ngày: {date_str}<br>"
        if anomalies_list:
            tooltip += f"<b>{len(anomalies_list)} Anomalies:</b><br>"
            # Sử dụng <br> để xuống dòng trong tooltip HTML
            tooltip += '<br>'.join(anomalies_list) 
        return tooltip

    combined_df['Hover_Text_Final'] = combined_df.index.to_series().apply(
        lambda date_obj: create_anomaly_tooltip(date_obj, anomaly_summary.get(date_obj.strftime('%Y-%m-%d'), []))
    )

    # Thêm một trace vô hình để kích hoạt tooltip chung
    fig.add_trace(go.Scatter(
        x=combined_df.index,
        y=[None] * len(combined_df), 
        mode='markers',
        marker=dict(size=1, opacity=0),
        name='Anomalies Summary',
        hovertemplate='%{text}<extra></extra>', 
        text=combined_df['Hover_Text_Final'],
        showlegend=False
    ))

    # ----------------------------------------------------
    # BƯỚC 4: Cập nhật Layout
    # ----------------------------------------------------
    fig.update_layout(
        title=title,
        xaxis_title='Date',
        yaxis_title=column_name,
        hovermode="x unified",
        autosize=False,
        width=1200,
        height=600,
    )
    
    return fig


##### ANOMALIES DÙNG DBSCAN

def detect_anomalies_from_dict(stocks_dict, eps=0.5, min_samples=5):
    # Danh sách để lưu trữ các DataFrame đã được xử lý
    processed_dfs = []
    
    stock_symbols = list(stocks_dict.keys())
    print("Bắt đầu xử lý cho các mã cổ phiếu:", ", ".join(stock_symbols))

    # --- 1 & 2. Lặp qua từng item trong dictionary để áp dụng DBSCAN ---
    for symbol, stock_df_original in stocks_dict.items():
        # Làm việc trên một bản sao để không thay đổi dữ liệu gốc
        stock_df = stock_df_original.copy()

        # Bỏ qua nếu không đủ dữ liệu
        if len(stock_df) < min_samples:
            print(f"Bỏ qua mã {symbol} do không đủ dữ liệu (cần ít nhất {min_samples} điểm).")
            continue

        # Chuẩn bị dữ liệu từ các cột có sẵn
        features = ['Close', 'Volume']
        X = stock_df[features]
        X_scaled = StandardScaler().fit_transform(X)

        # Áp dụng DBSCAN
        dbscan = DBSCAN(eps=eps, min_samples=min_samples)
        stock_df['Anomaly_DBSCAN'] = dbscan.fit_predict(X_scaled)
        
        # BƯỚC QUAN TRỌNG: Thêm cột 'Stock Symbol' vào DataFrame để có thể vẽ biểu đồ
        # với các màu khác nhau.
        stock_df['Stock Symbol'] = symbol
        
        processed_dfs.append(stock_df)

    # --- 3. Tổng hợp kết quả ---
    if not processed_dfs:
        print("Không có dữ liệu nào được xử lý thành công. Dừng lại.")
        return
        
    results_df = pd.concat(processed_dfs)

    # --- 4. Trực quan hóa kết quả ---

    # Sử dụng Plotly Express để tự động vẽ các đường line với màu khác nhau
    fig = px.line(
        results_df, 
        x=results_df.index, 
        y='Close', 
        color='Stock Symbol', # Dùng cột 'Stock Symbol' vừa tạo để phân biệt màu
        title='Stock Price Comparison with Combined DBSCAN Anomalies'
    )

    # Lọc ra tất cả các điểm bất thường
    anomalies = results_df[results_df['Anomaly_DBSCAN'] == -1]

    # Thêm một lớp đánh dấu (marker) cho các điểm bất thường
    fig.add_trace(go.Scatter(
        x=anomalies.index,
        y=anomalies['Close'],
        mode='markers',
        name='Anomaly',
        marker=dict(color='red', size=10, symbol='x'),
        customdata=anomalies['Stock Symbol'],
        hovertemplate='<b>Anomaly</b><br>Date: %{x}<br>Close: %{y}<br>Stock: %{customdata}<extra></extra>'
    ))

    fig.update_layout(
        xaxis_title='Date',
        yaxis_title='Close Price',
        legend_title='Stock Symbol'
    )

    return fig, results_df

# ###### ANOMALIES DÙNG AUTO ENCODER 


# def detect_multi_stock_anomalies_autoencoder(stocks_dict, training_ratio=0.8, epochs=50, percentile_threshold=95):
#     processed_dfs = []
    
#     stock_symbols = list(stocks_dict.keys())
#     print("Bắt đầu xử lý cho các mã cổ phiếu:", ", ".join(stock_symbols))

#     # --- Lặp qua từng cổ phiếu để xây dựng và huấn luyện mô hình riêng ---
#     for symbol, stock_df_original in stocks_dict.items():
#         print(f"Đang xử lý mã: {symbol}...")
#         data = stock_df_original.copy()
        
#         # 1. Chuẩn bị dữ liệu cho từng mã
#         data['Returns'] = data['Close'].pct_change()
#         data['Volatility'] = data['Returns'].rolling(window=10).std()
#         data.dropna(inplace=True)
        
#         features = ['Close', 'Volume', 'Returns', 'Volatility']
        
#         if len(data) < 20:
#             print(f"  -> Bỏ qua {symbol} do không đủ dữ liệu.")
#             continue

#         scaler = StandardScaler()
#         scaled_data = scaler.fit_transform(data[features])

#         # 2. Huấn luyện mô hình AutoEncoder RIÊNG cho mã này
#         train_size = int(len(scaled_data) * training_ratio)
#         train_data = scaled_data[:train_size]

#         input_dim = scaled_data.shape[1]
#         encoding_dim = 2

#         input_layer = Input(shape=(input_dim,))
#         encoder = Dense(8, activation="relu")(input_layer)
#         encoder = Dense(4, activation="relu")(encoder)
#         encoder = Dense(encoding_dim, activation="relu")(encoder)
#         decoder = Dense(4, activation="relu")(encoder)
#         decoder = Dense(8, activation="relu")(decoder)
#         decoder = Dense(input_dim, activation="linear")(decoder)
#         autoencoder = Model(inputs=input_layer, outputs=decoder)

#         autoencoder.compile(optimizer=Adam(learning_rate=0.001), loss='mse')
#         autoencoder.fit(
#             train_data, train_data,
#             epochs=epochs, batch_size=32, shuffle=False, verbose=0
#         )

#         # 3. Phát hiện bất thường trên dữ liệu của mã này
#         predictions = autoencoder.predict(scaled_data, verbose=0)
#         mse = np.mean(np.power(scaled_data - predictions, 2), axis=1)
#         threshold = np.percentile(mse, percentile_threshold)
        
#         data['is_anomaly'] = mse > threshold
#         data['Stock Symbol'] = symbol # Thêm cột mã cổ phiếu để vẽ biểu đồ
        
#         processed_dfs.append(data)

#     # --- 4. TỔNG HỢP VÀ TRỰC QUAN HÓA ---
#     if not processed_dfs:
#         print("Không có dữ liệu nào được xử lý thành công.")
#         return None, None
        
#     results_df = pd.concat(processed_dfs)


#     # Dùng Plotly Express để tự động vẽ các đường line với màu khác nhau
#     fig_anomalies = px.line(
#         results_df, 
#         x=results_df.index, 
#         y='Close', 
#         color='Stock Symbol',
#         title='Phát hiện Bất thường bằng AutoEncoder cho nhiều Cổ phiếu'
#     )
    
#     # Lọc và thêm TẤT CẢ các điểm bất thường lên biểu đồ
#     anomalies_df = results_df[results_df['is_anomaly']]
#     fig_anomalies.add_trace(go.Scatter(
#         x=anomalies_df.index,
#         y=anomalies_df['Close'],
#         mode='markers',
#         name='Anomaly',
#         marker=dict(color='red', size=10, symbol='x'),
#         customdata=anomalies_df['Stock Symbol'],
#         hovertemplate='<b>Anomaly</b><br>Date: %{x}<br>Close: %{y:.2f}<br>Stock: %{customdata}<extra></extra>'
#     ))

#     fig_anomalies.update_layout(
#         xaxis_title='Date',
#         yaxis_title='Close Price',
#         legend_title='Stock Symbol'
#     )
    
#     return fig_anomalies, results_df


# =======================
# 🧭 Dashboard Header
# =======================
st.header('💰 Portfolio Optimization', divider='green')

# -----------------------------------------------------------
# 1. METRICS (LUÔN HIỂN THỊ)
# -----------------------------------------------------------
st.markdown("### 📅 Daily Metrics")
# Đảm bảo bạn đã định nghĩa hàm display_portfolio_summary_metrics_daily(results)
display_portfolio_summary_metrics_daily(results)

st.markdown("### 📆 Yearly Metrics")
# Đảm bảo bạn đã định nghĩa hàm display_portfolio_summary_metrics_yearly(results)
display_portfolio_summary_metrics_yearly(results)
st.markdown("---") 

# -----------------------------------------------------------
# 2. VISUALIZATIONS (BẢO VỆ CÁC CHART DÙNG DỮ LIỆU HÀNG NĂM)
# -----------------------------------------------------------
# Lưu ý: Thay thế use_container_width=True bằng width='stretch'
# để tuân thủ cảnh báo của Streamlit.
PLOTLY_CONFIG = {'displayModeBar': False}
col1, col2 = st.columns((1,1), gap='large')

with col1:
    st.markdown("#### Variance & Volatility")
    # Biểu đồ 1: Variance (Luôn hiển thị)
    fig_var = visualize_variance_bar_plot(results["var_series"], color_bar="#29b5e8")
    st.pyplot(fig_var)
    
    # Biểu đồ 2: Volatility (Luôn hiển thị)
    fig_vol = visualize_annualized_volatility(results["var_series"], color_bar="#1f77b4")
    st.pyplot(fig_vol, width='stretch')
    
    st.markdown("---") 
    st.markdown("#### Correlation Heatmap")
    # Biểu đồ 3: Correlation (Luôn hiển thị)
    fig_corr = visualize_correlation_heatmap(results["correlation_matrix"])
    st.pyplot(fig_corr, width='stretch')
    

with col2:
    st.markdown("#### Efficient Frontier")
    
    # 🔥 BẢO VỆ CÁC BIỂU ĐỒ EF BẰNG ĐIỀU KIỆN
    if not portfolios.empty:
        # Biểu đồ 4: EF tương tác (Hiển thị các điểm Min Vol và Optimal)
        fig_effi_v2 = display_calculated_ef_interactive(
            portfolios_df=portfolios,       
            mean_returns=ind_er,            
            cov_matrix=yearly_cov,          
            table=close_prices,             
            risk_free_rate=rf               
        )
        st.plotly_chart(fig_effi_v2, use_container_width=True, config=PLOTLY_CONFIG)
        
        # Biểu đồ 5: EF đơn giản (Sử dụng các series tối ưu đã được tính)
        # Giữ lại nếu bạn cần 2 chart EF, nhưng đảm bảo nó được bảo vệ.
        fig_effi = plot_efficient_frontier_interactive(
            portfolios_df=portfolios,
            min_vol_port_series=min_vol_port,
            optimal_risky_port_series=optimal_risky_port
        )
        st.plotly_chart(fig_effi, use_container_width=True, config=PLOTLY_CONFIG)

    else:
        st.info("⚠️ Không thể vẽ Efficient Frontier: Dữ liệu lịch sử không đủ (cần ít nhất 2 năm).")


st.markdown("---") 
st.markdown("### 📈 Stock Price Comparison with Anomalies")
# -----------------------------------------------------------
# 3. ANOMALY CHART (LUÔN HIỂN THỊ)
# -----------------------------------------------------------
Z_THRESHOLD = 3

# Biểu đồ 6: Anomalies dùng z-score (Luôn hiển thị)
# Dùng stock_data (là dictionary thô) và close_prices (nếu hàm cần)
multi_fig = visualize_multi_anomalies_line_chart(
    multi_stock_data=stock_data,
    column_name='Close',
    z_score_threshold=Z_THRESHOLD,
    title='Stock Price Comparison with Combined Z-Score Anomalies'
)
st.plotly_chart(multi_fig, use_container_width=True, config=PLOTLY_CONFIG)

# Biểu đồ 7: Anomalies dùng DBSCAN (Luôn hiển thị)
fig, results = detect_anomalies_from_dict(
    stocks_dict=stock_data, 
    eps=0.8, 
    min_samples=10
)
if fig:
    st.plotly_chart(
        fig, 
        use_container_width=True,
        config=PLOTLY_CONFIG
    )

