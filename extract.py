# extract.py a pyhton file getting the extracted data form 
# UFC's current league and events

import requests
import json


# get url and put into json for python dict
response = requests.get("http://site.api.espn.com/apis/site/v2/sports/mma/ufc/events")
ufc_data = response.json()

# write into a file
with open("raw_data/ufc_data.json", "w", encoding="utf-8") as ufc_file:
    json.dump(ufc_data, ufc_file)

print(f"keys in data: {ufc_data.keys()}")