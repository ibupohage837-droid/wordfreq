#!/usr/bin/env python3
"""Count word frequencies in text."""
import argparse,json,re,sys
from collections import Counter
STOP=set("the a an and or of to in is it for on with as at by".split())
def frequencies(text,stopwords=False):
    words=re.findall(r"[A-Za-z][A-Za-z'-]*",text.lower())
    if stopwords: words=[w for w in words if w not in STOP]
    return Counter(words)
def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("path",nargs="?",default="-")
    ap.add_argument("--top",type=int,default=20);ap.add_argument("--stopwords",action="store_true");ap.add_argument("--json",action="store_true")
    a=ap.parse_args(argv); text=sys.stdin.read() if a.path=="-" else open(a.path,encoding="utf-8").read()
    top=frequencies(text,a.stopwords).most_common(a.top)
    print(json.dumps(dict(top),indent=2) if a.json else "\n".join(f"{w}\t{c}" for w,c in top))
    return 0
if __name__=="__main__": raise SystemExit(main())
