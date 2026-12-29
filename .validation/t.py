import numpy as np, pandas as pd, sys
from tslumen.profile.correlation import granger_causality
rng = np.random.default_rng(0); n = 200
x = rng.normal(size=n); y = np.roll(x, 1) * 0.3 + rng.normal(size=n)
walk = rng.normal(size=n).cumsum().cumsum().cumsum()
idx = pd.date_range("2020-01-01", periods=n, freq="D")
two = pd.DataFrame({"x": x, "y": y}, index=idx); three = two.assign(walk=walk)
p2, _, d2 = granger_causality(two, max_diff=0).result
p3, _, d3 = granger_causality(three, max_diff=0).result
pd1, _, _ = granger_causality(two.diff().dropna(), max_diff=0).result
print("x, y only: d =", d2); print(p2); print("x, y, walk: d =", d3); print(p3); print("x, y differenced once by hand"); print(pd1)
same = np.allclose(p2.values, p3.values, equal_nan=True); print("SAME-P-VALUES", same, "EQUAL-TO-DIFFERENCED", np.allclose(pd1.values, p3.values, equal_nan=True))
