import shutil
from pathlib import Path
import kagglehub
import pandas as pd

path = kagglehub.dataset_download("jealousleopard/goodreadsbooks")
print("Downloaded to:", path)

files = list(Path(path).glob("*.csv"))
print("CSV files:", [f.name for f in files])

shutil.copy(files[0], "books.csv")

df = pd.read_csv("books.csv", on_bad_lines="skip")
df.columns = df.columns.str.strip()

print("\nShape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nMissing values:\n", df.isna().sum())
print("\nDuplicate titles:", df.duplicated(subset="title").sum())
print("\nLanguages (top 8):\n", df["language_code"].value_counts().head(8))
print("\n--- sample ---")
print(df.head(5).to_string())