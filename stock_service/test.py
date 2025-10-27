import polars as pl

exp_tbl = "data/t_exp.parquet"
t_exp = pl.read_parquet(exp_tbl)

print(t_exp)