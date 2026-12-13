import nflreadpy as nfl

seasons = list(range(2017, 2026))

snaps = nfl.load_snap_counts(seasons).to_pandas()
print(snaps.columns.tolist())

watt = snaps[
    (snaps["player"] == "T.J. Watt")
    & (snaps["game_type"] == "REG")
    & (snaps["defense_snaps"] > 0)
]

print(watt.groupby("season")["week"].count())