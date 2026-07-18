"""
Rank candidates based on final score.
"""


def rank_candidates(candidates):
    """
    Sort candidates in descending order of score.
    """

    ranked = sorted(
        candidates,
        key=lambda x: x["final_score"],
        reverse=True
    )

    for rank, candidate in enumerate(ranked, start=1):
        candidate["rank"] = rank

    return ranked


def get_top_candidates(candidates, top_n=5):
    ranked = rank_candidates(candidates)
    return ranked[:top_n]