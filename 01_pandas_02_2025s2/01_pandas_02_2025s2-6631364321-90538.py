import pandas as pd
import json

"""
    ASSIGNMENT 1 (STUDENT VERSION):
    Using pandas to explore youtube trending data from (videos.csv and category_id.json) and answer the questions.
"""

def Q1():
    """
        1. How many rows are there in the videos.csv after removing duplications?
        - To access 'videos.csv', use the path '/data/videos.csv'.
    """
    # TODO: Paste your code here
    df = pd.read_csv('/data/videos.csv')
    df = df.drop_duplicates()
    return df.shape[0]

def Q2(vdo_df):
    '''
        2. How many VDO that have "dislikes" more than "likes"? Make sure that you count only unique title!
            - videos.csv has been loaded into memory and is ready to be utilized as vdo_df
            - The duplicate rows of vdo_df have been removed.
    '''
    # TODO: Paste your code here
    filtered = vdo_df[vdo_df['dislikes'] > vdo_df['likes']]
    return filtered['title'].nunique()

def Q3(vdo_df):
    '''
        3. How many VDO that are trending on 22 Jan 2018 with comments more than 10,000 comments?
            - videos.csv has been loaded into memory and is ready to be utilized as vdo_df
            - The duplicate rows of vdo_df have been removed.
            - The trending date of vdo_df is represented as 'YY.DD.MM'. For example, January 22, 2018, is represented as '18.22.01'.
    '''
    # TODO: Paste your code here
    filtered = vdo_df[(vdo_df['trending_date'] == '18.22.01') & (vdo_df['comment_count'] > 10000)]
    return filtered['title'].nunique()

def Q4(vdo_df):
    '''
        4. Which trending date that has the minimum average number of comments per VDO?
            - videos.csv has been loaded into memory and is ready to be utilized as vdo_df
            - The duplicate rows of vdo_df have been removed.
    '''
    # TODO: Paste your code here
    avg = vdo_df.groupby('trending_date')['comment_count'].mean()
    return avg.idxmin()

def Q5(vdo_df):
    '''
        5. Compare "Sports" and "Comedy", how many days that there are more total daily views of VDO in "Sports" category than in "Comedy" category?
            - videos.csv has been loaded into memory and is ready to be utilized as vdo_df
            - The duplicate rows of vdo_df have been removed.
            - You must load the additional data from 'category_id.json' into memory before executing any operations.
            - To access 'category_id.json', use the path '/data/category_id.json'.
    '''
    # TODO: Paste your code here
    with open('/data/category_id.json', 'r') as f:
      category = json.load(f)
    
    category_map = {}
    for item in category['items']:
      category_map[int(item['id'])] = item['snippet']['title']
    
    vdo_df = vdo_df.copy()
    vdo_df['category_name'] = vdo_df['category_id'].map(category_map)
    
    sports_df = vdo_df[vdo_df['category_name'] == 'Sports']
    comedy_df = vdo_df[vdo_df['category_name'] == 'Comedy']
    
    sports_daily = sports_df.groupby('trending_date')['views'].sum()
    comedy_daily = comedy_df.groupby('trending_date')['views'].sum()
    
    combined = pd.DataFrame({'sports': sports_daily, 'comedy': comedy_daily}).fillna(0)
    
    return (combined['sports'] > combined['comedy']).sum()