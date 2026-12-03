import json, os
import pathlib as pl

LIMIT = 140
JOKE = (pl.Path(__file__).parent / "entry.txt").read_text(encoding="utf-8").strip()

def deliver():
    run_dir = pl.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8", newline="\n")

def report(chars, ok):
    print(json.dumps({"chars": chars, "delivered": ok, "limit": LIMIT}))

if JOKE and len(JOKE) <= LIMIT:
    deliver()
    report(len(JOKE), True)
else:
    report(len(JOKE), False)
