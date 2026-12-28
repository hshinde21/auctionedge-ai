from load import df


def economy_of(name):
    player = df[df['bowler']==name]
    legal = player[player["wides"].isna() & player["noballs"].isna()]
    balls = len(legal)      # number of legal balls
    runs = player["runs_off_bat"].sum() + player["wides"].sum() + player["noballs"].sum()
    economy = runs * 6 / balls
    return economy
   

print("Bravo:", round(economy_of("DJ Bravo"), 2))
print("Bumrah:", round(economy_of("JJ Bumrah"), 2))

def death_economy_of(name):
    player = df[df["bowler"] == name].copy()
    player["over"] = player["ball"].str.split(".").str[0].astype(int)
    death_over = player[player["over"] >= 15]
    legal = death_over[death_over["wides"].isna() & death_over["noballs"].isna()]
    runs = death_over["runs_off_bat"].sum() + death_over["wides"].sum() + death_over["noballs"].sum()
    return runs * 6 / len(legal)

print("Bravo (death overs):", round(death_economy_of("DJ Bravo"), 2))
print("Bumrah (death overs):", round(death_economy_of("JJ Bumrah"), 2))



