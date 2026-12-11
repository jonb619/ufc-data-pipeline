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

existing_names = []
with engine.connect() as connection:
    result = connection.execute(text("SELECT name FROM weight_classes;"))
    for row in result:
        existing_names.append(row[0])

transform.weight_df = transform.weight_df[~transform.weight_df['name'].isin(existing_names)]
transform.weight_df.to_sql('weight_classes', engine, if_exists='append', index=False)

existing_fighter_names = []
with engine.connect() as connection:
    result = connection.execute(text("SELECT name FROM fighters;"))
    for row in result:
        existing_fighter_names.append(row[0])

transform.fighter_df = transform.fighter_df[~transform.fighter_df['name'].isin(existing_fighter_names)]
transform.fighter_df.to_sql('fighters', engine, if_exists='append', index=False)

existing_names_dates = []
with engine.connect() as connection:
    result = connection.execute(text("SELECT name, event_date FROM events;"))
    for row in result:
        existing_names_dates.append((row[0], str(row[1])))     
mask = pd.Series(list(zip(transform.events_df_final['name'], transform.events_df_final['event_date']))).isin(existing_names_dates).values
transform.events_df_final = transform.events_df_final[~mask]
transform.events_df_final.to_sql('events', engine, if_exists='append', index=False)


existing_fights = []
with engine.connect() as connection:
    result = connection.execute(text("SELECT event_id, fighter1_id, fighter2_id FROM fights;"))
    for row in result:
        existing_fights.append((row[0], row[1], row[2]))
        
mask = pd.Series(list(zip(transform.fights_df_final['event_id'], transform.fights_df_final['fighter1_id'], transform.fights_df_final['fighter2_id']))).isin(existing_fights).values
transform.fights_df_final = transform.fights_df_final[~mask]
transform.fights_df_final.to_sql('fights', engine, if_exists='append', index=False)


existing_rankings = []
with engine.connect() as connection:
    result = connection.execute(text("SELECT fighter_id, weight_class_id, date FROM rankings;"))
    for row in result:
        existing_rankings.append((row[0], row[1], str(row[2])))
        
mask = pd.Series(list(zip(transform.rankings_df_final['fighter_id'], transform.rankings_df_final['weight_class_id'], transform.rankings_df_final['date']))).isin(existing_rankings).values
transform.rankings_df_final = transform.rankings_df_final[~mask]
transform.rankings_df_final.to_sql('rankings', engine, if_exists='append', index=False)

print(transform.rankings_df_final.columns.tolist())
