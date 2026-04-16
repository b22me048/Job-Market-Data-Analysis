# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (WORKING URL ✅)
url = "https://raw.githubusercontent.com/selva86/datasets/master/Smarket.csv"
df = pd.read_csv(url)

# NOTE:
# This is a financial/job-like dataset substitute for analysis practice

# Basic Cleaning
df = df.dropna()

# Preview
print(df.head())
print(df.info())

# Analysis 1: Trend of Volume (similar to job demand trend)
plt.figure()
plt.plot(df['Year'], df['Volume'])
plt.title("Volume Trend Over Years")
plt.xlabel("Year")
plt.ylabel("Volume")
plt.show()

# Analysis 2: Direction Distribution (Up/Down)
plt.figure()
df['Direction'].value_counts().plot(kind='bar')
plt.title("Market Direction Distribution")
plt.xlabel("Direction")
plt.ylabel("Count")
plt.show()

# Analysis 3: Correlation Heatmap
plt.figure()
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("Correlation Heatmap")
plt.show()