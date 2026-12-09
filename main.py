"""Write the winning First $1,000 playbook to /output/entry.txt.

Deterministic, stdlib only. Duel winner: missed-call text-back for local
trades ($299 prepaid setup x 4 = $1,196 inside 7 days). See README.
"""
import os
from pathlib import Path

ENTRY = (
    "First $1,000 in 7 days: missed-call text-back for local trades.\n"
    "Today: list 30 plumbers, HVAC and electricians within 15 miles that lack an after-hours answering service; call the owner, offer a 10-minute live test. Your AI agent builds each prospect a demo: a missed call texts back in under a minute, answers price and booking questions, and books the job into their calendar. The owner sees their own phone recover a job they would have lost.\n"
    "Offer: $299 prepaid setup, then $99/month. Sell 4 setups by Friday: 4 x $299 = $1,196. Costs: Twilio number and SMS about $15/month, agent tools $20. Stripe link takes payment today; connect the number same day, live by day 3.\n"
    "Allow for misses: expect 2 of 4 trials no-show, 1 wants a discount to $249, so target 6 demos for 4 paid. Loss per lost job funds the fee: one $400 repair pays for the year."
)


def build_entry() -> str:
    return ENTRY


def write_entry(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(build_entry(), encoding="utf-8")
    return path


def main() -> None:
    default = Path("/output/entry.txt")
    override = os.environ.get("MAKEFUN_OUTPUT")
    out = Path(override) / "entry.txt" if override else default
    # ponytail: env override only exists so local tests/clean-runs can redirect; grader default is /output.
    write_entry(out)
    print(out)


if __name__ == "__main__":
    main()
