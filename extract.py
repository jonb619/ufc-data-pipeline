# extract.py a python file getting the extracted data form 
# UFC's current league and events

import pandas as pd

ufc_master = pd.read_csv("raw_data/ufc-master.csv")
ufc_upcoming = pd.read_csv("raw_data/upcoming.csv")

print(ufc_master.columns())