import nflreadpy as nfl
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

seasons = list(range(2017, 2026))

# 1. Games where Watt took defensive snaps
snaps = nfl.load_snap_counts(seasons).to_pandas()
played = snaps[
    (snaps["player"] == "T.J. Watt")
    & (snaps["game_type"] == "REG")
    & (snaps["defense_snaps"] > 0)
]
played_games = set(zip(played["season"], played["week"]))

# 2. Steelers defensive plays, loaded one season at a time to save memory
cols = ["season", "week", "season_type", "defteam", "play_type", "epa"]
frames = []
for season in seasons:
    pbp = nfl.load_pbp([season]).select(cols).to_pandas()
    pbp = pbp[
        (pbp["defteam"] == "PIT")
        & (pbp["season_type"] == "REG")
        & (pbp["play_type"].isin(["pass", "run"]))
        & (pbp["epa"].notna())
    ]
    frames.append(pbp)
    print("Loaded", season)
plays = pd.concat(frames)

# 3. Average EPA allowed per play in each game
games = plays.groupby(["season", "week"])["epa"].mean().reset_index(name="epa_allowed")
games["watt_played"] = [(s, w) in played_games for s, w in zip(games["season"], games["week"])]

with_watt = games[games["watt_played"]]["epa_allowed"]
without_watt = games[~games["watt_played"]]["epa_allowed"]

print("Games with Watt:", len(with_watt), "| avg EPA allowed per play:", round(with_watt.mean(), 3))
print("Games without Watt:", len(without_watt), "| avg EPA allowed per play:", round(without_watt.mean(), 3))

# 4. Welch's t-test (does not assume equal group sizes or variances)
t_stat, p_value = stats.ttest_ind(without_watt, with_watt, equal_var=False)
print("Welch t-test p-value:", round(p_value, 3))

# 5. Chart
means = [with_watt.mean(), without_watt.mean()]
errors = [with_watt.sem(), without_watt.sem()]
plt.figure(figsize=(7, 5))
plt.bar(["With Watt", "Without Watt"], means, yerr=errors, capsize=8, color=["steelblue", "firebrick"])
plt.axhline(0, color="black", linewidth=0.8)
plt.title("Steelers Defense: EPA Allowed Per Play")
plt.ylabel("EPA per play (lower is better)")
plt.tight_layout()
plt.savefig("watt_epa_chart.png")
plt.show()