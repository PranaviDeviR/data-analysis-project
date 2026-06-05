import pandas as pd
df=pd.read_csv("dataset.csv")
print(df.head())
print(df.shape)
print("\nDataset Info:")
print(df.info())
print("\nMissing Values:")
print(df.isnull().sum())
print("/nDuplicates:")
print(df.duplicated().sum())

df=df.drop_duplicates()
print("DUplicates removed!")
df=df.fillna("Unknown")
print(df.isnull().sum())
df.to_csv("cleaned_dataset.csv",index=False)
print("Cleaned dataset saved")


import matplotlib.pyplot as plt

type_counts=df["type"].value_counts()
type_counts.plot(kind="bar")
plt.title("Movies vs TV Shows")
plt.xlabel("Type")
plt.ylabel("count")
plt.savefig("Visualizations/chart1.png")
plt.show()

plt.figure(figsize=(8,5))
df["rating"].value_counts().head(10).plot(kind="bar")
plt.title("Top Ratings")
plt.savefig("Visualizations/chart2.png")
plt.show()

plt.figure(figsize=(8,5))
df["release_year"].hist(bins=20)
plt.title("Release Year Distribution")
plt.savefig("Visualizations/chart3.png")
plt.show()

import seaborn as sns
numeric_df=df.select_dtypes(include=['int64','float64'])
sns.heatmap(numeric_df.corr(),annot=True)
plt.savefig("Visualizations/chart4.png")
plt.show()
