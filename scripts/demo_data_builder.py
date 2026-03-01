import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(7)
syms = [f"S{i:03d}" for i in range(200)]
dates = pd.bdate_range('2016-01-01','2024-12-31')
rows = []
for s in syms:
    px = 100.0
    for d in dates:
        px *= float(np.exp(rng.normal(0.0002,0.02)))
        rows.append((s,d,px, rng.integers(10_000,100_000), rng.uniform(5e8,2e11), 'Sector'+str(rng.integers(1,12))))
df = pd.DataFrame(rows, columns=['symbol','date','close','volume','market_cap','sector'])
Path('data').mkdir(exist_ok=True)
df.to_parquet('data/ohlcv.parquet', index=False)
fund = df[['symbol','date','market_cap']].copy()
fund['fcf'] = rng.normal(1e8,5e7,len(fund))
fund['ev'] = fund['market_cap']*rng.uniform(0.8,1.2,len(fund))
fund['ebitda']=rng.normal(8e7,2e7,len(fund))
fund['roic']=rng.normal(0.12,0.03,len(fund))
fund['gross_margin']=rng.normal(0.35,0.08,len(fund))
fund['accruals']=rng.normal(0.05,0.03,len(fund))
fund['rev_yoy']=rng.normal(0.07,0.05,len(fund))
fund['eps_yoy']=rng.normal(0.08,0.07,len(fund))
fund.to_parquet('data/fundamentals.parquet',index=False)
ins = df[['symbol','date']].sample(5000, random_state=1).copy()
ins['filing_date']=ins['date']
ins['side']=rng.choice(['BUY','SELL'],len(ins))
ins['role']=rng.choice(['CEO','CFO','DIR'],len(ins))
ins['value_usd']=rng.uniform(5e4,5e6,len(ins))
ins.to_parquet('data/insider.parquet', index=False)
print('Demo datasets built under data/*.parquet')
