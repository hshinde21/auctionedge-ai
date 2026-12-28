from load import df

# 1. every ball has a bowler
print("missing bowler:", df["bowler"].isna().sum())

# 2. no ball saved twice
print("duplicates:", df.duplicated(["match_id", "innings", "ball"]).sum())

# 3. no over with more than 6 legal balls
legal = df[df["wides"].isna() & df["noballs"].isna()].copy()
legal["over"] = legal["ball"].str.split(".").str[0]
counts = legal.groupby(["match_id", "innings", "over"]).size()
print("overs above 6 legal balls:", (counts > 6).sum())
print(counts[counts > 6].head())
