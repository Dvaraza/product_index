import requests
import json
import pandas as pd
from datetime import datetime, timedelta

url_product_info = "https://api-seller.ozon.ru/v5/product/info/prices"
url_product_list = "https://api-seller.ozon.ru/v3/product/list"

headers = {
    "Client-Id": "",
    "Api-Key": "",
    'Content-Type': 'application/json'
    }
parametr_all_product = {
    "filter": {"visibility": "ALL"},
    "last_id": "",
    "limit": 1000
}

data_product_list = requests.post(url_product_list, headers=headers, json=parametr_all_product).json()
df = pd.DataFrame(data_product_list["result"]["items"])
df = df[['product_id']]


parametr_product_info = {
    "filter": {
        "visibility": "ALL"
    },
    "limit": 1000,
    "cursor": ""
}
data_product_info = requests.post(url_product_info, headers=headers, json = parametr_product_info).json()
all = []
for product in data_product_info.get("items", []):
    px = product.get("price_indexes", {})
    all.append({
        "product_id": product.get("product_id"),
        "Дата и время": datetime.now(),
        "external_index": (px.get("external_index_data") or {}).get("price_index_value"),
        "ozon_index": (px.get("ozon_index_data") or {}).get("price_index_value"),
        "self_index": (px.get("self_marketplaces_index_data") or {}).get("price_index_value"),
    })
df2 = pd.DataFrame(all)

merged = pd.merge(df, df2, on='product_id', how='outer')
# excel = merged.to_excel('product_index.xlsx', index=False)
print(merged)