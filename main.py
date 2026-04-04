#!/usr/bin/env python3
"""
TOPO-AGENT — Entry Point
Usage:
    python main.py                    # synthetic terrain
    python main.py --csv data/sample.csv   # from CSV
"""

import argparse
from agent.core import TopoAgent


def main():
    parser = argparse.ArgumentParser(description="TOPO-AGENT — Agentic Terrain Analysis")
    parser.add_argument("--csv", type=str, default=None,
                        help="Path to CSV file with x, y, z columns")
    args = parser.parse_args()

    agent = TopoAgent(csv_path=args.csv)
    agent.run()


if __name__ == "__main__":
    main()
