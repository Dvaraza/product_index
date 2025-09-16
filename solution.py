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

#print(token)
data_product_list = requests.post(url_product_list, headers=headers, json=parametr_all_product).json()

arr_product_id = []
def all_arr_id(data_product_list):
    for dat in data_product_list["result"]["items"]:
        arr_product_id.append(dat["product_id"])
    return arr_product_id
# print(all_arr_id(data_product_list))

parametr_product_info = {
    "filter": {
        "product_id": all_arr_id(data_product_list)
    },
    "limit": 1000,
    "cursor": ""
}
data_product_info = requests.post(url_product_info, headers=headers, json = parametr_product_info).json()

end_arr = []
for product in data_product_info.get("items", []):
    price_index = product.get('price_indexes', {})
    end_arr.append({
        "product_id": product.get('product_id'),
        "Дата и время": datetime.now(),
        "extermal": price_index.get('external_index_data', {}).get("price_index_value"),
        "ozon": price_index.get('ozon_index_data', {}).get("price_index_value"),
        "self_marketplaces":price_index.get('self_marketplaces_index_data', {}).get('price_index_value')
    })

df = pd.DataFrame(end_arr).rename(columns={
    "product_id": "id  товара",
    "extermal": "Индекс цены конкурентов (др. площадки)",
    "ozon": "Индекс цены конкурентов (Ozon)",
    "self_marketplaces": "Индекс цены на других площадках"
})
df.to_excel("product_indexes.xlsx", index=False)

print(df)
