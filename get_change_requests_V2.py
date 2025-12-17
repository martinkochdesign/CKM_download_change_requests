"""
License: Apache 2.0 License
Copyright: 2025, CatSalut. Servei Català de la Salut
Author: Martin A. Koch, PhD
"""

import pandas as pd
import requests

# works with CKM version >= 1.21.0 (CKM international is not updated)
URLS = [
    'https://ckm-test.oceaninformatics.com',    #0
    'https://arketyper.no',                     #1
    'https://ckm.salut.gencat.cat/',            #2
    'https://ckm.openehr.org'                   #3
]


baseurl = URLS[0] #select the url you want to query
header = {"accept": "application/json"}

def get_JSON_from_CKM_size(url, header, size, max_chunks=100):
    print('Downloading JSON bite-sized')
    json_list = []
    offset = 0
    for _ in range(max_chunks):
        url_sized = f"{url}?size={size}&offset={offset}"
        response = requests.get(url_sized, headers=header)
        if response.status_code != 200:
            print(f"Error: Received status code {response.status_code}")
            break
        chunk = response.json()
        if not chunk:  # empty list
            break
        json_list.extend(chunk)
        offset += size
    return json_list

#get the information in JSON format
myJSON = get_JSON_from_CKM_size(baseurl + '/ckm/rest/v1/change-requests',header,100)



# Create a Pandas dataframe. Normalize to flatten ckmResource into separate columns
df = pd.json_normalize(myJSON)

# Save to Excel
df.to_excel('change_requests.xlsx', index=False)
