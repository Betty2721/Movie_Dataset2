import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data
file_path = r'C:\Users\Richoya\Desktop\Movie_Dataset2\movies_updated.csv'
df = pd.read_csv(file_path)

# Remove rows where budget, gross, or score are missing
df = df.dropna(subset=['budget', 'gross', 'score'])

# Verify the result
print(f"Movies remaining after cleaning: {len(df)}")