import nflreadpy as nfl
import pandas as pd
import matplotlib.pyplot as plt

# Complete seasons only (the current season is unfinished)
seasons = list(range(2017, 2026))

# Load one season at a time and keep only Watt's regular-season rows
rows = []
for season in seasons:
    s = nfl.load_player_stats([season]).to_pandas()
    rows.append(s[(s["player_display_name"] == "T.J. Watt") & (s["season_type"] == "REG")])
watt = pd.concat(rows)

# Season totals
df = watt.groupby("season").agg(
    games=("week", "count"),
    sacks=("def_sacks", "sum"),
    qb_hits=("def_qb_hits", "sum"),
    forced_fumbles=("def_fumbles_forced", "sum"),
).reset_index()
# Games played from snap counts (more reliable than stat lines)
snaps = nfl.load_snap_counts(seasons).to_pandas()
played = snaps[
    (snaps["player"] == "T.J. Watt")
    & (snaps["game_type"] == "REG")
    & (snaps["defense_snaps"] > 0)
]
games_played = played.groupby("season")["week"].count().rename("games_played").reset_index()
df = df.merge(games_played, on="season")
df["games"] = df["games_played"]
df["sacks_per_game"] = df["sacks"] / df["games"]
# Steelers regular-season games each year, from the schedule
sched = nfl.load_schedules(seasons).to_pandas()
pit = sched[(sched["game_type"] == "REG") & ((sched["home_team"] == "PIT") | (sched["away_team"] == "PIT"))]
team_games = pit.groupby("season").size().rename("team_games").reset_index()

df = df.merge(team_games, on="season")
df["games_missed"] = df["team_games"] - df["games"]

print(df)

# Two charts
fig, ax = plt.subplots(1, 2, figsize=(14, 5))
ax[0].plot(df["season"], df["sacks_per_game"], marker="o")
ax[0].set_title("T.J. Watt: Sacks Per Game")
ax[1].bar(df["season"], df["games_missed"], color="firebrick")
ax[1].set_title("T.J. Watt: Games Missed")
plt.tight_layout()
plt.savefig("watt_summary.png")
plt.show()