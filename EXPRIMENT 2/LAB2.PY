"""
Session 2: Data Cleaning & Manipulation with NumPy and Pandas
Student: M.PRANAV KAUSHIK
Run in a Jupyter Notebook cell.
"""
import time
from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path.cwd()
TITANIC_FILE = DATA_DIR / "titanic.csv"
TITANIC_URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv"
if TITANIC_FILE.exists() and TITANIC_FILE.stat().st_size < 1000:
    TITANIC_FILE.unlink()

if not TITANIC_FILE.exists():
    try:
        pd.read_csv(TITANIC_URL).to_csv(TITANIC_FILE, index=False)
        print("Titanic dataset downloaded.")
    except Exception as error:
        print(f"Download failed ({error.__class__.__name__}), creating a small sample file.")
        sample = pd.DataFrame({
            "survived": [0, 1, 1, 0, 1, 0, 1, 1, 1],
            "pclass": [3, 1, 3, 1, 2, 3, 1, 2, 2],
            "sex": ["male", "female", "female", "male", "female",
                    "male", "male", "female", "female"],
            "age": [22, 38, None, 35, 27, None, 54, 14, 27],
            "fare": [7.25, 71.28, 7.92, 53.10, 13.00, 8.05, 51.86, 30.07, 30.07],
            "embarked": ["S", "C", "S", None, "S", "S", "S", "C", "C"],
        })
        sample = pd.concat([sample, sample.iloc[[1]]], ignore_index=True)  # add a duplicate row
        sample.to_csv(TITANIC_FILE, index=False)

df = pd.read_csv(TITANIC_FILE)
print("Shape (rows, columns):", df.shape)
print(df.head())
print("\nData types:")
print(df.dtypes)
print("\nMissing values per column:")
print(df.isna().sum())
print("\nDuplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()
df["age"] = df["age"].fillna(df["age"].median())
df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])
df["survived"] = df["survived"].astype(int)
df["pclass"] = df["pclass"].astype("category")
df["sex"] = df["sex"].astype("category")

print("\nAfter cleaning:")
print("Shape:", df.shape)
print("Missing values left:", df.isna().sum().sum())
print("Duplicate rows left:", df.duplicated().sum())
print("\nData types:")
print(df.dtypes)

adult_survivors_first = df[(df["age"] >= 18) & (df["survived"] == 1) & (df["pclass"] == 1)]
print("\nAdult first-class survivors:", len(adult_survivors_first))

top_fares = df.sort_values("fare", ascending=False).head(5)
print("\nTop 5 fares:")
print(top_fares[["pclass", "sex", "age", "fare"]])

summary = df.groupby(["pclass", "sex"], observed=True).agg(
    passengers=("survived", "count"),
    survival_rate=("survived", "mean"),
    avg_fare=("fare", "mean"),
).round(2)
print("\nSummary by class and sex:")
print(summary)
SERVICE_RATE = 0.10
fares = df["fare"].to_numpy()
fares_big = np.resize(fares, 100000)  # repeat the fares to make the timing meaningful

start = time.perf_counter()
loop_result = []
for fare in fares_big:
    loop_result.append(fare * (1 + SERVICE_RATE))
loop_time = time.perf_counter() - start

start = time.perf_counter()
vector_result = fares_big * (1 + SERVICE_RATE)
vector_time = time.perf_counter() - start

print("\nFare with 10% service charge:")
print(f"Python loop: {loop_time:.5f} seconds")
print(f"NumPy vectorised: {vector_time:.5f} seconds")
print("Results match:", np.allclose(loop_result, vector_result))