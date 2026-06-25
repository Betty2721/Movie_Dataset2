import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the data
file_path = r'C:\Users\Richoya\Desktop\Movie_Dataset2\movies_updated.csv'
df = pd.read_csv(file_path)

# 2. Clean the data (Crucial!)
df = df.dropna(subset=['budget', 'gross', 'genre'])

# 3. Ensure numeric
df['budget'] = pd.to_numeric(df['budget'])
df['gross'] = pd.to_numeric(df['gross'])

# 4. Calculate ROI (The missing step!)
df['ROI'] = (df['gross'] - df['budget']) / df['budget']

# 5. Identify the top 10 genres by movie count
top_10_genres = df['genre'].value_counts().nlargest(10).index

# 6. Filter the dataframe
df_top_genres = df[df['genre'].isin(top_10_genres)]

# 7. Create a Box Plot
plt.figure(figsize=(14, 8))
sns.boxplot(data=df_top_genres, x='genre', y='ROI')

plt.title('ROI Distribution by Top 10 Genres')
plt.xticks(rotation=45)
plt.show()