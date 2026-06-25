import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data
file_path = r'C:\Users\Richoya\Desktop\Movie_Dataset2\movies_updated.csv'
df = pd.read_csv(file_path)

# 1. Ensure the columns are numeric (in case they were read as strings)
df['budget'] = pd.to_numeric(df['budget'], errors='coerce')
df['gross'] = pd.to_numeric(df['gross'], errors='coerce')

# 2. Calculate ROI
# We use .fillna(0) if you want to handle cases where budget might be 0 to avoid errors
df['ROI'] = (df['gross'] - df['budget']) / df['budget']

# 3. View the results
print("--- ROI Calculation (First 5 rows) ---")
print(df[['name', 'budget', 'gross', 'ROI']].head())