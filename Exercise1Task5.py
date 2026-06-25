import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# 1. Load the data
file_path = r'C:\Users\Richoya\Desktop\Movie_Dataset2\movies_updated.csv'
df = pd.read_csv(file_path)

# 2. Clean data first (Drop rows with missing values)
df = df.dropna(subset=['budget', 'gross', 'score'])

# 3. Ensure numeric
df['budget'] = pd.to_numeric(df['budget'])
df['gross'] = pd.to_numeric(df['gross'])

# 4. Calculate ROI
df['ROI'] = (df['gross'] - df['budget']) / df['budget']

# 5. Get the top 10 movies by ROI
top_10_roi = df.nlargest(10, 'ROI')

# 6. Create the plot using RAW values (no logs)
fig, ax = plt.subplots(figsize=(12, 8))
sns.scatterplot(data=df, x='budget', y='gross', ax=ax, alpha=0.3)

# 7. Annotate the top 10
for i, row in top_10_roi.iterrows():
    ax.annotate(row['name'], (row['budget'], row['gross']), 
                fontsize=9, fontweight='bold', alpha=0.8)

plt.title('Top 10 Movies by ROI (Raw Dollars)')
plt.xlabel('Budget ($)')
plt.ylabel('Gross Revenue ($)')
plt.show()