#!/usr/bin/env python3
import argparse, os, glob, random, pandas as pd
def read_tsv(p): return pd.read_csv(p, sep="\t")
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sources", nargs="+", required=True)
    ap.add_argument("--count", type=int, default=30)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    cards = []
    for folder in args.sources:
        for p in glob.glob(os.path.join(folder, "*.tsv")):
            try:
                df = read_tsv(p)
                for _, r in df.iterrows():
                    front = str(r.get("Front","")).strip()
                    back = str(r.get("Back","")).strip()
                    tags = str(r.get("Tags","")).strip()
                    if front and back:
                        cards.append((front, back, tags))
            except Exception as e:
                print("Skip", p, e)
    if len(cards) < 10: raise SystemExit("Not enough cards to build a mock.")
    answers = [b for _, b, _ in cards]
    random.shuffle(answers)
    selected = random.sample(cards, min(args.count, len(cards)))
    rows = []
    for front, correct_back, tags in selected:
        correct_text = correct_back.splitlines()[0].replace("Correct: ","").strip() if "Correct:" in correct_back else correct_back[:80]
        distractors = []
        for a in answers:
            if a != correct_back and a not in distractors:
                distractors.append(a)
            if len(distractors) >= 3: break
        opts = [correct_text] + [d.splitlines()[0].replace("Correct: ","").strip() if "Correct:" in d else d[:80] for d in distractors[:3]]
        random.shuffle(opts)
        letters = ['A','B','C','D']
        mapping = dict(zip(letters, opts))
        correct_letter = [k for k,v in mapping.items() if v == correct_text][0]
        front_mc = front + "\n\n" + "\n".join([f"{l}. {mapping[l]}" for l in letters])
        back_text = f"Correct: {correct_letter}\n\nDerived from repo cards. Review for quality."
        rows.append({"Front": front_mc, "Back": back_text, "Extra":"", "Tags": (tags + " mode:mock exam").strip()})
    out = pd.DataFrame(rows, columns=["Front","Back","Extra","Tags"])
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    out.to_csv(args.output, sep="\t", index=False)
    print(f"Wrote {args.output} with {len(out)} questions.")
if __name__ == "__main__":
    main()