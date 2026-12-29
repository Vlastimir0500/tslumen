import warnings; warnings.filterwarnings('ignore')
import numpy as np, pandas as pd, inspect
from gs_quant.timeseries.statistics import min_, max_
from gs_quant.timeseries.econometrics import vol_swap_volatility, volatility
idx=pd.date_range('2025-01-01',periods=8); p=pd.Series([100,110,110,110,110,110,110,110.],index=idx)
r=np.log(p/p.shift())
for n in (3,4,5):
    got=vol_swap_volatility(p,n_days=n); print('n_days',n); print(pd.DataFrame({'got':got,'mean of n-1 returns':(np.sqrt(252*(r**2).rolling(n-1).mean())*100).reindex(got.index),'mean of n returns':(np.sqrt(252*(r**2).rolling(n,min_periods=1).mean())*100).reindex(got.index)}).round(3).to_string())
for f in (min_,max_):
    for name,a in {'[s, 1.5]':[pd.Series([1.,2.],index=idx[:2]),1.5],'[s, t]':[pd.Series([1.,2.],index=idx[:2]),pd.Series([2.,1.],index=idx[:2])],'[c, d] constant':[pd.Series([1.,1.],index=idx[:2]),pd.Series([2.,2.],index=idx[:2])]}.items():
        try: print(f.__name__,name,f(a).tolist())
        except Exception as e: print(f.__name__,name,type(e).__name__,e)
print(inspect.getsource(vol_swap_volatility)); print(inspect.getsource(min_))
