import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the data
file_path = r'C:\Users\Richoya\Desktop\Movie_Dataset2\movies_updated.csv'
df = pd.read_csv(file_path)

# Apply log10 transformation for better scaling
# We add +1 to avoid log(0) errors if any budget/gross is 0
df['log_budget'] = np.log10(df['budget'] + 1)
df['log_gross'] = np.log10(df['gross'] + 1)

plt.figure(figsize=(12, 8))

sns.scatterplot(
    data=df, 
    x='log_budget', 
    y='log_gross', 
    hue='score', 
    size='votes',
    sizes=(20, 200),
    palette='viridis',
    alpha=0.6
)

plt.title('Movie Performance (Log Scale: Budget vs. Gross)')
plt.xlabel('Log10 of Budget')
plt.ylabel('Log10 of Gross Revenue')
plt.tight_layout()
plt.show()