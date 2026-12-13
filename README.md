# T.J. Watt Career Analytics

Python analysis of T.J. Watt's career production, availability, and impact on the Steelers' defense from 2017 to 2025, using nflreadpy, pandas, matplotlib, and SciPy.

## Part 1: Career Production and Availability

### Question
How have T.J. Watt's sack production and games played changed across his career?

### Key Findings
- His best sacks-per-game season was 2021 at 1.50 (22.5 sacks in 15 games).
- He missed the most games in 2022, missing 7 of 17, and recorded 5.5 sacks that year.
- After 19.0 sacks in 2023, his total fell to 11.5 in 2024 and 7.0 in 2025, when his 0.50 sacks per game was the lowest since 2017.
- He missed three or fewer games in eight of nine seasons, so 2022 stands out as the exception.

![Watt summary](watt_summary.png)

### Method
Weekly player stats and the Steelers' regular-season schedule came from nflreadpy. Games played come from snap counts (games with at least one defensive snap), and games missed is the Steelers' scheduled games minus games played. I excluded the current, unfinished season.

### Validation
I compared games, sacks, QB hits, and forced fumbles for all nine seasons against Pro Football Reference. My first method counted games from stat lines and was one game off in 2024, so I switched to snap counts, which match Pro Football Reference for all nine seasons.

## Part 2: Team Defensive Impact (EPA)

### Question
Did the Steelers' defense perform differently in games T.J. Watt missed?

### Method
I used nflreadpy play-by-play data for 2017 to 2025 regular-season pass and run plays against the Steelers' defense. For each game I calculated average EPA (expected points added) allowed per play, where lower is better for a defense. Snap counts identified the games in which Watt played defensive snaps. I compared the two groups with Welch's t-test, which does not assume equal group sizes.

### Findings
- In 135 games with Watt, the Steelers allowed -0.032 EPA per play.
- In 14 games without Watt, they allowed +0.095 EPA per play.
- The difference of about 0.13 EPA per play was statistically significant (Welch t-test, p = 0.009).

![Watt EPA impact](watt_epa_chart.png)

### Limitations
Only 14 games fall in the without-Watt group, and those games also differ in opponent, other injuries, and game situation. The result shows an association, not proof that Watt caused the difference.

## Tools
Python, pandas, matplotlib, SciPy, nflreadpy

## Setup
pip install -r requirements.txt

## Run
python watt_stats.py
python watt_epa_impact.py