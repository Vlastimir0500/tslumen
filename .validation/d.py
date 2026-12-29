import numpy as np, pandas as pd
from dtale.column_builders import ColumnBuilder, clean_code
df = pd.DataFrame(dict(a=[0, 1, 2, 9, 10, np.nan]))
b = ColumnBuilder("1", "bins", "Col", {"col": "a", "operation": "cut", "bins": 5}); print("BINS", b.builder.build_test(df))
df = pd.DataFrame(dict(foo=["  ", "New York", "a\u200bb"]))
for c in ["space_vals_to_empty", "hidden_chars"]:
    cfg = {"col": "foo", "cleaners": [c]}
    print(c, ColumnBuilder("1", "cleaning", "Col", cfg).builder.build_column(df).tolist())
    try:
        s = dict(s=df["foo"]); exec("\n".join(clean_code(c, {})), s); print("  exported", s["s"].tolist())
    except Exception as e: print("  exported", type(e).__name__, e)
