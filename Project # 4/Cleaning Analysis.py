import pandas as pd
df=pd.read_csv("netflix_titles.csv")
print(df.info())
print(df.isnull().sum())
df["director"].fillna("Unknown",inplace=True)
df["cast"].fillna("Unknown",inplace=True)
df["country"].fillna("Unknown",inplace=True)
df.dropna(subset=["date_added", "rating"],inplace=True)
print(df.isnull().sum())
print(df.duplicated().sum())
df['date_added'] = pd.to_datetime(df['date_added'].str.strip())

df['movie_duration_mins'] = df[df['type'] == 'Movie']['duration'].str.replace(' min', '').astype(float)


df['tv_show_seasons'] = df[df['type'] == 'TV Show']['duration'].str.replace(' Season', '').str.replace('s', '').astype(float)

df[['type', 'duration', 'movie_duration_mins', 'tv_show_seasons']].head()
print(df[['type', 'duration', 'movie_duration_mins', 'tv_show_seasons']].head())
df.to_csv("netflix_titles_cleaned.csv", index=False)