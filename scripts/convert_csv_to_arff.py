import pandas as pd
import os

# Define paths
raw_csv = "data/raw/student-mat.csv"
processed_dir = "data/processed"
output_arff = os.path.join(processed_dir, "student-mat.arff")

# Ensure the processed directory exists
os.makedirs(processed_dir, exist_ok=True)

# Read the CSV with the correct delimiter
df = pd.read_csv(raw_csv, sep=';')

# Strip quotes from string columns to avoid ARFF parsing issues
for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = df[col].astype(str).str.replace('"', '')

# Force grades to be numeric (they were quoted in the CSV)
for col in ['G1', 'G2', 'G3']:
    df[col] = pd.to_numeric(df[col])

# Explicitly define the categorical (nominal) columns
nominal_cols = [
    'school', 'sex', 'address', 'famsize', 'Pstatus', 'Mjob', 'Fjob', 
    'reason', 'guardian', 'schoolsup', 'famsup', 'paid', 'activities', 
    'nursery', 'higher', 'internet', 'romantic'
]

header = []
header.append("@relation student-mat\n")

# Generate the ARFF header
for col in df.columns:
    if col in nominal_cols:
        unique_vals = df[col].unique()
        nominal_vals = "{" + ",".join(map(str, unique_vals)) + "}"
        header.append(f"@attribute {col} {nominal_vals}")
    else:
        header.append(f"@attribute {col} numeric")

header.append("\n@data")

# Write the ARFF file
with open(output_arff, 'w') as f:
    f.write("\n".join(header) + "\n")
    
    # Write the data rows
    for index, row in df.iterrows():
        row_data = [str(val) for val in row]
        f.write(",".join(row_data) + "\n")

print(f"Successfully converted {raw_csv} to {output_arff}")