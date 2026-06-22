"""Sweep retrieval-fusion weights / threshold against the eval harness.

Phase 2 of the super roadmap: naively enabling semantic recall regressed
quality, so we tune the fusion via the eval gate to find a config where
semantic does not hurt (and ideally helps weak categories).
"""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from eval_recall import _summary, run_eval  # noqa: E402

from xsneural_memory.core.brain import BrainConfig  # noqa: E402


def _w(g: float, s: float, lex: float) -> tuple[tuple[str, float], ...]:
    return (("graph", g), ("semantic", s), ("lexical", lex))


# Threshold is the dominant lever (fusion weights had no measurable effect on
# the eval). Sweep the embedding similarity threshold; OFF is the lexical floor.
CONFIGS: dict[str, BrainConfig] = {
    "semantic OFF (lexical)": BrainConfig(embedding_enabled=False),
    "ON sim>=0.40": BrainConfig(embedding_similarity_threshold=0.40),
    "ON sim>=0.35": BrainConfig(embedding_similarity_threshold=0.35),
    "ON sim>=0.30 (default)": BrainConfig(embedding_similarity_threshold=0.30),
    "ON sim>=0.25": BrainConfig(embedding_similarity_threshold=0.25),
}


async def main() -> None:
    print(
        f"{'config':24} {'P@5':>6} {'R@5':>6} {'NDCG':>6} "
        f"| {'para-R':>7} {'para-NDCG':>9} {'lat':>6}"
    )
    for name, cfg in CONFIGS.items():
        report, lat = await run_eval(config=cfg)
        s = _summary(report, lat, 5)
        para = s["category_breakdown"].get("paraphrase", {})
        print(
            f"{name:24} {s['mean_precision']:>6.3f} {s['mean_recall']:>6.3f} "
            f"{s['mean_ndcg']:>6.3f} | {para.get('recall', 0):>7.3f} "
            f"{para.get('ndcg', 0):>9.3f} {s['latency_median_ms']:>6.1f}"
        )


if __name__ == "__main__":
    asyncio.run(main())
