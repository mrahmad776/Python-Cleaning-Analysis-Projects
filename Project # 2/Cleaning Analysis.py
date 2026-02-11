import pandas as pd
import numpy as np
df=pd.read_csv("train.csv")
print(df.head())
print(df.info())
print(df.isnull().sum())
print(df.duplicated().sum())
print(df["Item_Fat_Content"].value_counts())

map_fat={
    "LF":"Low Fat",
    "low fat" : "Low Fat",
    "reg" : "Regular Fat"
}
df["Item_Fat_Content"]=df["Item_Fat_Content"].replace(map_fat)
print(df["Item_Fat_Content"])
avg_weight=df["Item_Weight"].mean()
df["Item_Weight"].fillna(avg_weight,inplace=True)
print(df.isnull().sum())
# 'e' lagana mat bhulein
mode_size = df["Outlet_Size"].mode()[0]

# Ab fill karein
df['Outlet_Size'].fillna(mode_size, inplace=True)

# Check
print(mode_size)
df.to_csv("cleaned_data.csv", index=False)
