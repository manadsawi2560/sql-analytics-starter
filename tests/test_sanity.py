import pandas as pd
from sql_analytics_starter import connect_mem, load_dataframe, run_sql


def test_duckdb_query_sum():
    con = connect_mem()
    df = pd.DataFrame({"grp": ["A", "A", "B"], "val": [1, 2, 3]})
    load_dataframe(con, df, "sales")
    out = run_sql(con, "SELECT grp, SUM(val) AS s FROM sales GROUP BY grp ORDER BY grp")
    assert list(out["grp"]) == ["A", "B"]
    assert list(out["s"]) == [3, 3]
