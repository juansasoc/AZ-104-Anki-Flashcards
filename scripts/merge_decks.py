#!/usr/bin/env python3
import argparse, os, glob, pandas as pd
def read_tsv(p): return pd.read_csv(p, sep="\t")
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", nargs="+", required=True)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    frames = []
    for folder in args.input:
        for p in glob.glob(os.path.join(folder, "*.tsv")):
            try:
                df = read_tsv(p)
                for col in ["Front","Back","Extra","Tags"]:
                    if col not in df.columns: df[col] = ""
                frames.append(df[["Front","Back","Extra","Tags"]])
            except Exception as e:
                print("Skip", p, e)
    if not frames:
        print("No TSVs found."); return
    out = pd.concat(frames, ignore_index=True)
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    out.to_csv(args.output, sep="\t", index=False)
    print("Wrote", args.output, "with", len(out), "cards.")
if __name__ == "__main__":
    main()