import pandas as pd

# CSV file load
df = pd.read_csv("data.csv")

# Missing values fill
df.fillna(0, inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Save clean file
df.to_csv("clean_data.csv", index=False)

print("Data cleaned successfully ✅")