from pathlib import Path
import pandas as pd

files = [f for f in Path("data/raw").glob("*.csv")
         if not f.name.endswith("_info.csv") and f.name != "all_matches.csv"]

df = pd.concat([pd.read_csv(f, dtype={"ball": str}, low_memory=False)
                for f in files], ignore_index=True)

print("matches:", len(files))
print("shape:", df.shape)
print("duplicates:", df.duplicated(["match_id", "innings", "ball"]).sum())