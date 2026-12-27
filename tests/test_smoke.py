import pandas as pd

def test_one_match_loads():
    df = pd.read_csv("data/raw/1082591.csv")
    assert df.shape[1] == 27
    assert "TS Mills" in df["bowler"].values