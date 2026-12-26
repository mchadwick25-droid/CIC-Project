"""Joining rankings. Pure functions over internal passage ids."""
from typing import Mapping, Sequence


def weighted_rrf(rankings: Mapping[str, Sequence[int]], weights: Mapping[str, float], k: int) -> list[tuple[int, float]]:
    scores: dict[int, float] = {}
    for name, ranking in rankings.items():
        weight = weights.get(name, 0.0)
        if weight:
            for position, item in enumerate(ranking, 1):
                scores[item] = scores.get(item, 0.0) + weight / (k + position)
    return sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
