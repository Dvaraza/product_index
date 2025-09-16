import requests
import json
import pandas as pd
from datetime import datetime, timedelta


url_price = "https://api-seller.ozon.ru/v5/product/info/prices"
url = "https://api-seller.ozon.ru/v3/product/list"

headers = {
    "Client-Id": "",
    "Api-Key": "",
    'Content-Type': 'application/json'
    }
parametr = {
    "filter": {"visibility": "ALL"},
    "last_id": "",
    "limit": 1000
}

#print(token)
data = requests.post(url, headers=headers, json=parametr)

data = data.json()

# print(json.dumps(data, indent=2, ensure_ascii=False))

def arr_product(data):
    arr_product_id = []
    for item in data["result"]["items"]:
        arr_product_id.append(item['product_id'])
    return arr_product_id

# print(arr_product(data))

parametr_price = {
    "filter": {
        "product_id": arr_product(data)
    },
    "limit": 1000,
    "cursor": ""
}

data_price = requests.post(url_price, headers=headers, json=parametr_price)
data_price = data_price.json()
#print(json.dumps(data_price, indent=2, ensure_ascii=False))

#1273895102


end_index = []
item = data_price['items']
for ite in item:
    end_index.append({
        "id продукта": ite["product_id"],
        "Дата": datetime.now(),
        "Индекс цены конкурентов (др. площадки)": ite["price_indexes"]["external_index_data"]["price_index_value"],
        "Индекс цены конкурентов (Ozon)": ite["price_indexes"]["ozon_index_data"]["price_index_value"],
        "Индекс цены на других площадках": ite["price_indexes"]["self_marketplaces_index_data"]["price_index_value"]
        })
    
end_index=pd.DataFrame(end_index)
print(end_index)


