import requests
import json

url = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001"
params = {
    "Authorization": "CWA-24CFA903-427F-4281-9AA5-DB80DE9089CE",
    "locationName": "Taipei"
}

response = requests.get(url, params=params, verify=False)

data = response.json()
print(json.dumps(data, indent=4, ensure_ascii=False))
