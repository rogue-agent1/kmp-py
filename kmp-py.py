#!/usr/bin/env python3
"""KMP string matching algorithm."""
import argparse
def build_lps(pat):
    lps=[0]*len(pat); l=0; i=1
    while i<len(pat):
        if pat[i]==pat[l]: l+=1; lps[i]=l; i+=1
        elif l: l=lps[l-1]
        else: lps[i]=0; i+=1
    return lps
def kmp_search(text,pat):
    lps=build_lps(pat); matches=[]; i=j=0
    while i<len(text):
        if text[i]==pat[j]: i+=1; j+=1
        if j==len(pat): matches.append(i-j); j=lps[j-1]
        elif i<len(text) and text[i]!=pat[j]:
            if j: j=lps[j-1]
            else: i+=1
    return matches
def main():
    p=argparse.ArgumentParser(); p.add_argument("pattern"); p.add_argument("file")
    a=p.parse_args()
    text=open(a.file).read()
    matches=kmp_search(text,a.pattern)
    print(f"Found {len(matches)} matches at positions: {matches[:20]}")
if __name__=="__main__": main()
