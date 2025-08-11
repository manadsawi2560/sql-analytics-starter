from __future__ import annotations
import duckdb
import pandas as pd


def connect_mem() -> duckdb.DuckDBPyConnection:
    """สร้าง DuckDB connection ในหน่วยความจำ"""
    return duckdb.connect(database=":memory:")


def load_dataframe(con: duckdb.DuckDBPyConnection, df: pd.DataFrame, name: str = "t") -> None:
    """ลงทะเบียน DataFrame เป็นตารางใน DuckDB"""
    con.register(name, df)


def run_sql(con: duckdb.DuckDBPyConnection, sql: str) -> pd.DataFrame:
    """รันคำสั่ง SQL และคืนค่าเป็น DataFrame"""
    return con.execute(sql).df()
