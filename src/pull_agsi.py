import requests
import os
from dotenv import load_dotenv
import time
import pandas as pd
rows,page=[],1
load_dotenv()
key=os.getenv('API_KEY')

url = "https://agsi.gie.eu/api"
if key is None:
    raise SystemExit("API_KEY not found in .env")
rows,page=[],1
while True:
    res= requests.get(url,headers={'x-key':key},params={'country':'DE','page':page,'size':300})
    res.raise_for_status()
    datas=res.json()
    rows.extend(datas['data'])
    if page>=datas['last_page']:
        break
    page=page+1
    time.sleep(0.5)
print(len(rows))

df=pd.DataFrame(rows)
print(df.shape)
print(df.dtypes)
df.to_csv('data.csv',index=False)
