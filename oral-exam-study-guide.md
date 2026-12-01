# Group 105 - Oral Exam Study Guide (condensed)

Week 10, with your TA. Each person answers 1-3 questions drawn from our EDA submission and analysis plan. Individual scores; you cannot help a teammate mid-exam. Every member must understand every part.

## Cheat sheet - memorize

- **Leagues/seasons:** MLB + NBA (NHL dropped after proposal feedback); seasons ending 2014-2019, 2022-2025. 2020/2021 skipped (COVID schedules).
- **Data:** MLB Stats API via MLB-StatsAPI (24,296 games = 48,592 team-game rows); NBA via nba_api (12,300 games = 24,600 team-game rows). One row = one TEAM in one GAME.
- **Split:** first 25% of each team's games vs last 75%; cutoff per team-season (MLB ~41 games, NBA 21; MLB teams play 161-163 games).
- **Top teams:** top 8 by early win% per league-season (25% of 30 = 7.5, rounded up; ties alphabetical). 10 seasons x 8 = 80 team-seasons per league; 300 total team-seasons per league.
- **Headline numbers:** correlations early->late win%: NBA r = 0.706, MLB r = 0.513; score-diff: NBA 0.710, MLB 0.564. Decline rates: MLB 18/80 = 22.5%, NBA 15/80 = 18.75%. Change in win%: median 0 both leagues; NBA spread larger (SD 0.129 vs 0.091).

## Core questions (highest yield)

1. **Research question?** Two parts: (a) which league has the highest proportion of early top-25% teams that fall below league median late; (b) how strongly early win% and early standardized score diff predict late win%, by league. Matters because it tests whether a hot start is signal or noise.
2. **How did the question change?** Proposal had NHL; feedback graded it "Developing," so we narrowed to MLB + NBA for cleaner, comparable data (both official APIs, both 30 teams).
3. **What do we add beyond prior work?** Wolfson et al. (2018) found NBA games most informative about team strength, MLB least - but used random games. We add the early-vs-late framing, a decline-rate definition, and cross-league comparison via standardized score diffs.
4. **Hypothesis?** Lower decline proportion in NBA; stronger early-late associations in NBA. EDA agrees directionally (correlations and decline rates) but significance not yet tested.
5. **Why NBA over MLB despite fewer early games?** Past research: NBA games are more informative per game; MLB has more game-to-game randomness. The proposal predicted the opposite (relying on MLB's 41-game sample) - we reversed it based on the literature.
6. **What are the four data-quality fixes?** (1) NBA PLUS_MINUS corrupted in 184 rows -> derived points allowed from opponent's PTS on same GAME_ID; (2) MLB 32 suspended games duplicated -> drop_duplicates(game_id, keep='last'); (3) team renames (Indians->Guardians 2022, Athletics->Athletics 2025) -> merged, 32 labels back to 30 franchises; (4) rain-shortened 1-1 Cubs-Pirates tie (game_id 449244, 9/29/2016) never replayed -> both teams win = 0. Also dropped 380 postponed + 6 cancelled MLB games (no result to lose).
7. **Why standardize score differential?** Runs vs points are different scales; z-score within each league-season makes magnitudes comparable (does not fix schedule strength, which is our main confounder).
8. **Missing values?** Completed games have no missing scores. Dropped = only games with no outcome, so no bias. NBA fix above replaces the corrupted column instead of imputing.
9. **Decline definition?** Top-8 early teams whose late win% falls below their league's median late win% that season.
10. **Figure choices (one-liners)?** Scatter for continuous-vs-continuous (Graphs 1, 5); bars for few correlations (2) and two proportions (4); boxplots when spread matters (3 - NBA spread larger due to 21-game sample); by-season views for robustness (6, 7 - NBA stronger in 9 of 10 seasons; exceptions 2023 win%, 2022 score diff).
11. **Analysis plan?** (1) Bootstrap CIs + permutation tests for each league's correlation, plus a test of the NBA-MLB correlation difference; (2) two-proportion test on 22.5% vs 18.75% decline rates. Right methods: distribution-free, suited to bounded win% and two binomial proportions; n = 80 per league means limited power.
12. **Main confounder / limitation?** Strength of schedule (early record depends on opponents faced); also no injury/rest data, and top-8 samples can repeat dynasties so the 80 are not fully independent.
13. **How do we know results are real, not chance?** Permutation p-values and bootstrap CIs (correlations), two-proportion test (decline rates), plus the 9-of-10-season robustness check. A null result would mean "no detectable difference," not "no difference."
14. **Ethics?** Public game results, no human subjects, no individuals singled out (franchises only); minimal harm; we frame it as descriptive analytics. Standardization keeps the cross-league comparison fair.

## Rapid-fire facts

- Raw MLB table: one row per GAME, 30 columns. Raw NBA log: one row per TEAM-GAME, 28 columns (keep SEASON_ID, TEAM_ABBREVIATION, GAME_ID, GAME_DATE, MATCHUP, WL, PTS, PLUS_MINUS).
- Final combined schema (12 cols): league, season, game_id, game_date, game_number, team, opponent, win, score_for, score_against, score_diff, home_away.
- Analysis unit: team-season (NOT team-game) - avoids pseudo-replication.
- Roles: Kevin - RQ/hypothesis/EDA viz; Viola - background/data quality/analysis; Tanuj - background/cleaning; Ritu - Data wrangling/EDA/Graphs/Captions; Connor - data pipeline/timeline/AI table/assembly.
- Repo: data/00-raw, data/02-processed, modules/ (team_season.py aggregation), results/ (saved figures), notebooks 00-03.
- Every notebook ends with an AI/Outside Help table; external ideas/code must be attributed.

## Building on Checkpoint #2 Feedback
- Figure 6 context: 
- Figure 3 analysis: This figure shows how each team's win % changed between the first 25% of the season and the rest. Both leagues are centered near 0, which is expected because league-wide win % always averages .500. However, the NBA has a higher spread (SD = 0.129) than the MLB (SD = 0.091), which reflects larger swings in win percentage, likely driven by the NBA's smaller early-season sample size (21 vs 41 MLB)- even though NBA teams maintain a stronger overall correlation.

## Study plan

1. Memorize the cheat sheet, then quiz each other out loud from this list.
2. Drill hardest on: the four quality fixes (#6), decline-rate numbers (#1-5, #9), and the analysis plan (#11-13) - those are visible in our submission.
3. Practice the two-sentence research question until automatic; it is the likely opener.
