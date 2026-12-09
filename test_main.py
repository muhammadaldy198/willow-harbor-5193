import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location("main", ROOT / "main.py")
main = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main)

ENTRY = (
    "First $1,000 in 7 days: missed-call text-back for local trades.\n"
    "Today: list 30 plumbers, HVAC and electricians within 15 miles that lack an after-hours answering service; call the owner, offer a 10-minute live test. Your AI agent builds each prospect a demo: a missed call texts back in under a minute, answers price and booking questions, and books the job into their calendar. The owner sees their own phone recover a job they would have lost.\n"
    "Offer: $299 prepaid setup, then $99/month. Sell 4 setups by Friday: 4 x $299 = $1,196. Costs: Twilio number and SMS about $15/month, agent tools $20. Stripe link takes payment today; connect the number same day, live by day 3.\n"
    "Allow for misses: expect 2 of 4 trials no-show, 1 wants a discount to $249, so target 6 demos for 4 paid. Loss per lost job funds the fee: one $400 repair pays for the year."
)
# ponytail: EXPECTED duplicates ENTRY on purpose; test fails if main text drifts from duel winner.


def test_entry_is_the_winning_playbook_and_fits_gate():
    text = main.build_entry()
    assert text == ENTRY
    assert 1 <= len(text) <= 900
    assert text.strip()
    assert "$1,000" in text and "7 days" in text
    assert "4 x $299 = $1,196" in text


def test_main_writes_output_file(tmp_path):
    out = tmp_path / "output" / "entry.txt"
    main.write_entry(out)
    assert out.read_text(encoding="utf-8") == main.build_entry()


def test_clean_run_via_cli_writes_output_entry(tmp_path):
    env_out = tmp_path / "output"
    result = subprocess.run(
        [sys.executable, str(ROOT / "main.py")],
        cwd=ROOT,
        env={"PATH": "/usr/bin:/bin", "MAKEFUN_OUTPUT": str(env_out)},
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    written = (env_out / "entry.txt").read_text(encoding="utf-8")
    assert written == main.build_entry()
    assert 1 <= len(written) <= 900
