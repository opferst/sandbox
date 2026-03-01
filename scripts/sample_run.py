import requests
base='http://localhost:8000'
strategy=requests.post(base+'/strategies',json={'name':'baseline','version':'v1','enabled':True,'base_config_json':{}}).json()
run=requests.post(base+'/runs',json={'strategy_id':strategy['id'],'mode':'backtest'}).json()
print('Created run', run['id'])
