#!/usr/bin/env python3
"""Search the slide library. No installs needed.

  python find_slides.py timeline roadmap --items 5
  python find_slides.py risk matrix --background light --color blue
  python find_slides.py --chart bar --category charts --limit 20
"""
import argparse, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent


def main():
    a = argparse.ArgumentParser(description="Search the slide library")
    a.add_argument("words", nargs="*", help="words to look for; slides matching all of them come first")
    a.add_argument("--category", help="part of a category name")
    a.add_argument("--deck", help="part of a source deck name, for a matching style")
    a.add_argument("--items", type=int, help="number of points, steps or options")
    a.add_argument("--chart", help="bar, line, pie, doughnut ...")
    a.add_argument("--background", choices=["light", "mid", "dark"])
    a.add_argument("--color", help="blue, teal, green, orange, red ...")
    a.add_argument("--table", action="store_true")
    a.add_argument("--no-animation", action="store_true")
    a.add_argument("--limit", type=int, default=10)
    a.add_argument("--json", action="store_true", help="full records, for scripts and AI agents")
    o = a.parse_args()
    words = [w.lower() for w in o.words]
    hits = []
    with open(ROOT / "catalog" / "slides.jsonl", encoding="utf-8") as fh:
        for line in fh:
            s = json.loads(line)
            title, cat = s["title"].lower(), s["category"].lower().replace("_", " ")
            deck, body = s["deck"].lower().replace("_", " "), " ".join(s["keywords"])
            found = sum(w in title or w in cat or w in deck or w in body for w in words)
            if words and not found:
                continue
            if o.category and o.category.lower().replace("_", " ") not in cat:
                continue
            if o.deck and o.deck.lower().replace("_", " ") not in deck:
                continue
            if o.items and s["items"] != o.items:
                continue
            if o.chart and not any(c.lower().startswith(o.chart.lower()) for part in s["charts"] for c in part.split("+")):
                continue
            if o.background and s["background"] != o.background:
                continue
            if o.color and o.color.lower() not in s["colors"]:
                continue
            if (o.table and not s["table"]) or (o.no_animation and s["animated"]):
                continue
            score = sum(4 * (w in title) + 3 * (w in cat) + (w in body) + (w in deck) for w in words)
            hits.append((-found, -score, s["kb"], s["file"], s))
    exact = [h for h in hits if -h[0] == len(words)]
    partial = bool(hits) and not exact
    hits = sorted(exact or hits, key=lambda h: h[:4])
    shown = [h[4] for h in hits[: o.limit]]
    if o.json:
        print(json.dumps(shown, ensure_ascii=False, indent=1))
        return
    if partial:
        print("No slide matches every word. Closest matches:")
    print(f"{len(hits)} matches, showing {len(shown)}")
    for s in shown:
        print(f"\n{s['title'] or '(untitled)'}  [{s['deck']}]")
        print(f"  slide:   {s['file']}\n  preview: {s['preview']}")
        if s["credit_required"]:
            print(f"  credit:  {s['credit_required']}")


if __name__ == "__main__":
    main()
