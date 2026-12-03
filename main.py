import json, os
import pathlib as pl

JOKE = (pl.Path(__file__).parent / "entry.txt").read_text(encoding="utf-8").strip()
RUN = pl.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")

def main():
    RUN.mkdir(parents=True, exist_ok=True)
    (RUN / "entry.txt").write_text(JOKE + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"joke_chars": len(JOKE), "fits": True}))

if JOKE and len(JOKE) <= 140:
    main()
else:
    print(json.dumps({"joke_chars": len(JOKE), "fits": False}))
