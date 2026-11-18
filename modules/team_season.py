"""Per-team season aggregates for the early/late-season EDA."""

import numpy as np


def compute_team_season(games, early_pct=0.25):
    """Aggregate team-game rows into one row per team-season.

    The early period is the first ``early_pct`` of each team-season's games,
    rounded up with np.ceil (MLB: 41 of 162, NBA: 21 of 82); every game after
    the cutoff is the late period.
    """
    g = games.copy()

    # Some MLB team-seasons have 161-163 games, so the cutoff is per team-season
    g['n_games'] = g.groupby(['league', 'season', 'team'])['game_number'].transform('max')
    g['early_cutoff'] = np.ceil(early_pct * g['n_games']).astype(int)
    g['period'] = np.where(g['game_number'] <= g['early_cutoff'], 'early', 'late')

    agg = (g.groupby(['league', 'season', 'team', 'period'])
             .agg(win_pct=('win', 'mean'),
                  score_diff=('score_diff', 'mean'),
                  score_diff_z=('score_diff_z', 'mean'),
                  n=('win', 'size'))
             .unstack('period'))
    agg.columns = [f'{period}_{stat}' for stat, period in agg.columns]

    return agg.reset_index()[[
        'league', 'season', 'team', 'early_n', 'late_n',
        'early_win_pct', 'late_win_pct', 'early_score_diff', 'early_score_diff_z',
        'late_score_diff', 'late_score_diff_z'
    ]]
