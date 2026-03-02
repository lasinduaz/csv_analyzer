import pandas as pd
df = pd.read_csv('mother_name.cvs')
# print(df.to_string())

# Remove missed data 
new_df = df.dropna()
print(new_df.to_string())