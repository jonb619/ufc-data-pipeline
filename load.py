import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os
from sqlalchemy import create_engine, text
import transform

load_dotenv()

db_host = os.getenv('DB_HOST')
db_port = os.getenv('DB_PORT')
db_user = os.getenv('DB_USER')
db_password = os.getenv('DB_PASSWORD')
db_name = os.getenv('DB_NAME')
print(db_host, db_port, db_user, db_name)

connection_string = f"mysql+pymysql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
engine = create_engine(connection_string)

with engine.connect() as connection:
    result = connection.execute(text("SHOW TABLES;"))
    for row in result:
        print(row)

transform.weight_df.to_sql('weight_classes', engine, if_exists='append', index=False)
transform.fighter_df.to_sql('fighters', engine, if_exists='append', index=False)
transform.events_df_final.to_sql('events', engine, if_exists='append', index=False)
transform.fights_df_final.to_sql('fights', engine, if_exists='append', index=False)
transform.rankings_df_final.to_sql('rankings', engine, if_exists='append', index=False)
print(transform.rankings_df_final.columns.tolist())