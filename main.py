#!/usr/bin/env python3
"""Write a short plan for making $1,000 in the first week with an AI agent.

The plan is written to /output/entry.txt (created if needed).
Stdlib only, deterministic: the same plan text on every run.
"""

import os

PLAN = (
    "Day 1: pick one job your AI agent can finish in a day: a booking page "
    "with auto-replies for local plumbers, dentists, or salons that still "
    "take bookings by phone. The agent searches your town, lists 60 "
    "businesses with no online booking, and drafts a personal email to "
    "each owner. Day 2: send all 60 emails. Offer a one-day setup for "
    "$260: a booking page plus an auto-reply for common questions. Days "
    "3-5: build each sold setup with the agent, one page, one reply flow, "
    "tested before handover. Days 6-7: chase owners who replied but have "
    "not paid yet. Most owners ignore you: expect about 1 reply in 15 "
    "emails and 1 sale in 4 replies, so 60 emails should land 4 sales. "
    "4 x $260 = $1,040, minus about 3% Stripe fees ($31) = $1,009. "
    "Startup cost: $0, free tiers and a Stripe payment link; money lands "
    "the day you send the link. Today: list 20 local businesses in your "
    "town with no booking button."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
