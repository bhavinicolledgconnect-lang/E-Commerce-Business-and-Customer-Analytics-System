
import pandas as pd
import os

DATA_PATH = "Dataset/Cleaned"

files = os.listdir(DATA_PATH)

print("\n========== DATA VALIDATION STARTED ==========\n")

for file in files:

    if file.endswith(".csv"):

        df = pd.read_csv(os.path.join(DATA_PATH, file))

        print("Dataset:", file)
        print("Rows:", df.shape[0])
        print("Columns:", df.shape[1])
        print("Missing Values:", df.isnull().sum().sum())
        print("Duplicate Rows:", df.duplicated().sum())

        print("-----------------------------------")

print("\n========== DATA VALIDATION COMPLETED ==========")
