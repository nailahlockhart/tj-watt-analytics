# T.J. Watt Career Analytics

Python analysis of T.J. Watt's career production and availability from 2017 to 2025, using nflreadpy, pandas, and matplotlib.

## Question
How have T.J. Watt's sack production and games played changed across his career?

## Key Findings
- His best sacks-per-game season was 2021 at 1.50 (22.5 sacks in 15 games).
- He missed the most games in 2022, missing 7 of 17, and recorded 5.5 sacks that year.
- After 19.0 sacks in 2023, his total fell to 11.5 in 2024 and 7.0 in 2025, when his 0.50 sacks per game was the lowest since 2017.
- He missed three or fewer games in eight of nine seasons, so 2022 stands out as the exception.

## Chart
![Watt summary](watt_summary.png)

## Method
Weekly player stats and the Steelers' regular-season schedule came from nflreadpy. Games missed is the Steelers' scheduled games minus the games with a stat line for Watt. I excluded the current, unfinished season.

## Validation
I compared games, sacks, QB hits, and forced fumbles for all nine seasons (2017 to 2025) against Pro Football Reference. Everything matched except games played in 2024, where my data shows 16 and Pro Football Reference shows 17. This is likely a game where he played without recording a stat, so the method can overstate games missed by one. Snap counts would be a more reliable measure and are a next step.

## Tools
Python, pandas, matplotlib, nflreadpy

## How to run
pip install nflreadpy pandas matplotlib pyarrow
python watt_stats.py