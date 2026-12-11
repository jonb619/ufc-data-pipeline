import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()

db_host = os.getenv('DB_HOST')
db_port = os.getenv('DB_PORT')
db_user = os.getenv('DB_USER')
db_password = os.getenv('DB_PASSWORD')
db_name = os.getenv('DB_NAME')

connection_string = f"mysql+pymysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
engine = create_engine(connection_string)

fights_df = pd.read_sql("""SELECT *
From fights""", engine)
fights_df.to_csv('fights.csv', index=False)

weight_classes_df = pd.read_sql("""SELECT *
From weight_classes""", engine)
weight_classes_df.to_csv('weight_classes.csv', index=False)

fighters_df = pd.read_sql("""SELECT *
From fighters""", engine)
fighters_df.to_csv('fighters.csv', index=False)

events_df = pd.read_sql("""SELECT *
From events""", engine)
events_df.to_csv('events.csv', index=False)

rankings_df = pd.read_sql("""SELECT *
From rankings""", engine)
rankings_df.to_csv('rankings.csv', index=False)