from __future__ import annotations

import argparse
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="stock-briefing",
        description="Run the stock briefing crew for a ticker.",
    )
    parser.add_argument("ticker", help="Ticker symbol, e.g. NVDA, AAPL, MSFT")
    return parser.parse_args()


def main() -> None:
    src_path = Path(__file__).parent / "src"
    if src_path.exists():
        sys.path.insert(0, str(src_path))

    from sample_project.crew import ScratchProject

    args = parse_args()
    ScratchProject().crew().kickoff(inputs={"ticker": args.ticker.upper()})


if __name__ == "__main__":
    main()
