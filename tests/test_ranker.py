from models.ranker import rank_candidates

candidates = [
    {
        "name": "Alice",
        "final_score": 91.4,
        "recommendation": "Highly Recommended"
    },
    {
        "name": "Bob",
        "final_score": 78.63,
        "recommendation": "Recommended"
    },
    {
        "name": "Charlie",
        "final_score": 85.2,
        "recommendation": "Recommended"
    },
]

ranked = rank_candidates(candidates)

print("\nCandidate Rankings\n")

for candidate in ranked:
    print(
        f"Rank {candidate['rank']} | "
        f"{candidate['name']} | "
        f"{candidate['final_score']}% | "
        f"{candidate['recommendation']}"
    )