# Foundations of Programming in Empirical Science | Week 9
# Lidor Dahan

import pandas as pd
import matplotlib.pyplot as plt

### 1. Load the data
df = pd.read_csv("titanic.csv")

### 2. Print the number of passengers and mean age
print(len(df))
print(df["Age"].mean())

### 3. Create and save the histogram
df["Age"].plot.hist()
plt.title("Age of passengers")
plt.xlabel("Age")
plt.savefig("age_hist.png", dpi=300)