import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the data
file_path = r'C:\Users\Richoya\Desktop\Movie_Dataset2\movies_updated.csv'
df = pd.read_csv(file_path)

plt.figure(figsize=(12, 8))

# We use 'hue' for score and 'size' for votes
scatter = sns.scatterplot(
    data=df, 
    x='budget', 
    y='gross', 
    hue='score',         # Color shows the Rating Score
    size='votes',        # Size of dot shows popularity (Number of Votes)
    sizes=(20, 200),     # Define minimum and maximum dot size
    palette='viridis',   # A good color scale for ratings
    alpha=0.6            # Transparency helps when dots overlap
)

plt.title('Movie Performance: Budget vs. Gross (Size=Votes, Color=Score)')
plt.xlabel('Budget ($)')
plt.ylabel('Gross Revenue ($)')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left') # Move legend outside
plt.tight_layout()
plt.show()