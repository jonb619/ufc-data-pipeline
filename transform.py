import pandas as pd
import numpy as np

ufc_master = pd.read_csv("raw_data/ufc-master.csv")
ufc_upcoming = pd.read_csv("raw_data/upcoming.csv")

# weight_classes table
weight_class = ufc_master['weight_class'].unique()
weight_dict = {"id": list(range(1,len(weight_class) + 1)),
               "name": weight_class}
weight_df = pd.DataFrame(weight_dict)


# fighters table
fighter1 = ufc_master['R_fighter']
fighter2 = ufc_master['B_fighter']
fighter_list = pd.concat([fighter1, fighter2]).unique()
fighter_dict = {"id": list(range(1,len(fighter_list) + 1)),
               "name": fighter_list}
fighter_df = pd.DataFrame(fighter_dict)


# events table
events_df = ufc_master.drop_duplicates(subset=['date', 'location'])
title_check = ufc_master.groupby(['date', 'location'])['title_bout'].any()
title_check = title_check.reset_index()
merged_df = pd.merge(events_df, title_check, on=['date', 'location'], how='left')
merged_df = merged_df.rename(columns={'title_bout_y': 'has_title_fight'})
merged_df = merged_df.drop(columns=['title_bout_x'])
events_source = pd.read_csv("raw_data/event.csv")
merged_with_names = pd.merge(merged_df, events_source[['event_name', 'date', 'location']], on=['date', 'location'], how='left')
merged_with_names['event_type'] = np.where(merged_with_names['event_name'].str.startswith('UFC Fight Night'), 'Fight Night', 'Numbered Event')
merged_with_names = merged_with_names.rename(columns={'event_name': 'name'})
merged_with_names['id'] = list(range(1,len(merged_with_names['name']) + 1))
events_df_final = merged_with_names[['id', 'name', 'date', 'event_type']].copy()
events_df_final = events_df_final.rename(columns={'date': 'event_date'})


# fights table
fights_df = ufc_master[['Winner', 'R_fighter', 'B_fighter', 'weight_class', 'date', 'location', 'finish', 'finish_round', 'finish_round_time']].copy()
fights_df['winner_name'] = np.where(fights_df['Winner'] == 'Red', fights_df['R_fighter'], fights_df['B_fighter'])
fighter_df_renamed = fighter_df.rename(columns={'name': 'winner_name'})
fights_df = pd.merge(fights_df, fighter_df_renamed, on='winner_name', how='left')
fights_df = fights_df.rename(columns={'id': 'winner_id'})
fighter_df_renamed = fighter_df.rename(columns={'name': 'R_fighter'})
fights_df = pd.merge(fights_df, fighter_df_renamed, on='R_fighter', how='left')
fights_df = fights_df.rename(columns={'id': 'R_fighter_id'})
fighter_df_renamed = fighter_df.rename(columns={'name': 'B_fighter'})
fights_df = pd.merge(fights_df, fighter_df_renamed, on='B_fighter', how='left')
fights_df = fights_df.rename(columns={'id': 'B_fighter_id'})
fights_df = fights_df.rename(columns={'R_fighter_id': 'fighter1_id', 'B_fighter_id': 'fighter2_id'})
weight_df_renamed = weight_df.rename(columns={'name': 'weight_class'})
fights_df = pd.merge(fights_df, weight_df_renamed, on='weight_class', how='left')
fights_df = fights_df.rename(columns={'id': 'weight_class_id'})
events_search = merged_with_names[['date', 'location', 'id']]
fights_df = pd.merge(fights_df, events_search, on=['date', 'location'], how='left')
fights_df = fights_df.rename(columns={'id': 'event_id'})
fights_df = fights_df.rename(columns={'finish': 'method', 'finish_round': 'round', 'finish_round_time': 'time'})
fights_df['round'] = fights_df['round'].astype('Int64')
fights_df_final = fights_df[['event_id', 'fighter1_id', 'fighter2_id', 'winner_id', 'weight_class_id', 'method', 'round', 'time']].copy()
fights_df_final['method'] = fights_df_final['method'].fillna('Unknown')

# rankings table
red_rankings_df = ufc_master[['R_fighter', 'R_match_weightclass_rank', 'weight_class', 'date']].copy()
red_rankings_renamed = red_rankings_df.rename(columns={'R_fighter': 'name', 'R_match_weightclass_rank': 'rank_position'})
blue_rankings_df = ufc_master[['B_fighter', 'B_match_weightclass_rank', 'weight_class', 'date']].copy()
blue_rankings_renamed = blue_rankings_df.rename(columns={'B_fighter': 'name', 'B_match_weightclass_rank': 'rank_position'})
rankings_df = pd.concat([red_rankings_renamed, blue_rankings_renamed])
rankings_df = rankings_df[rankings_df['rank_position'].notna()]
rankings_df = pd.merge(rankings_df, fighter_df, on='name', how='left')
rankings_df = rankings_df.rename(columns={'id': 'fighter_id'})
weight_df_renamed = weight_df.rename(columns={'name': 'weight_class'})
rankings_df = pd.merge(rankings_df, weight_df_renamed, on='weight_class', how='left')
rankings_df = rankings_df.rename(columns={'id': 'weight_class_id'})
rankings_df['rank_position'] = rankings_df['rank_position'].astype(int)
rankings_df_final = rankings_df[['fighter_id', 'weight_class_id', 'rank_position', 'date']].copy()
