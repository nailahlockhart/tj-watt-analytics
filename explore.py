import nflreadpy as nfl

stats = nfl.load_player_stats([2024]).to_pandas()
print(stats.columns.tolist())

watt = stats[stats["player_display_name"].str.contains("Watt")]
print(watt[["player_display_name", "team", "week", "def_sacks"]].head())