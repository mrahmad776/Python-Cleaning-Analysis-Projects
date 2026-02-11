import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv("test.csv")
print(df.head())
print(df.info())
# pehlee ham column drop kertee highest missing values wala
df.drop(["Cabin"],axis=1,inplace=True)
avg_age=df["Age"].mean()
df["Age"].fillna(avg_age,inplace=True)
print(df)
print(df["Age"])
df.dropna(subset=["Embarked"],inplace=True)
gander={"male":0,"female":1}
df["Sex"]=df["Sex"].map(gander)
print(df)
chnage_embarked={"S":0,"C":1,"Q":2}
df["Embarked"]=df["Embarked"].map(chnage_embarked)  
print(df)
print(df.duplicated().sum())
print(df.isnull().sum())
df["Fare"].fillna(50,inplace=True)
print(df["Fare"])
print(df)
print(df.duplicated().sum())
print(df.isnull().sum())
df.to_csv("cleaned_data.csv",index=False)