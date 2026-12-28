from unicodedata import name

from load import df
player = df[df["bowler"] == name].copy()
player["over"] = player["ball"].str.split(".").str[0].astype(int)
death_over = player[player["over"] >= 15]
legal = death_over[death_over["wides"].isna() & death_over["noballs"].isna()]
balls = len(legal)      # number of legal balls
runs = death_over["runs_off_bat"].sum() + death_over["wides"].sum() + death_over["noballs"].sum()
economy = runs * 6 / len(legal)
print("economy:", economy)

# df["over"] = df["ball"].str.split(".").str[0].astype(int)
# delieveries = df[(df['match_id']==335994) & (df['innings']==2) & (df['over']==10)]
# print(delieveries[["ball", "bowler", "runs_off_bat", "wides", "noballs"]])

# count = df.groupby(["match_id", "innings", "over"]).size()
# print(delieveries)
# bravo = df[df['bowler']=='DJ Bravo']
# legal_bravo = bravo[bravo["wides"].isna() & bravo["noballs"].isna()]
# print("overs bravo bowloed in the whole data " , len(bravo))
# print("all deliveries:", len(bravo))
# print("legal balls:", len(legal_bravo))
# print("wides and no-balls:", len(bravo) - len(legal_bravo))

# balls = len(legal_bravo)      # number of legal balls
# overs = balls//6
# print("overs bowled by bravo:", overs)

# print("legal_bravo columns:", legal_bravo.columns)
# print("bravo columns:", bravo.columns)

# runs = bravo["runs_off_bat"].sum() + bravo["wides"].sum() + bravo["noballs"].sum()
# print("runs conceded by bravo:", runs) 
# economy = runs * 6 / len(legal_bravo)
# print("economy of bravo:", economy)



  