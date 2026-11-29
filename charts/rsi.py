"""RSI 14 (Wilder) - użycie: python3 rsi.py plik.json (lista close'ów albo {"c": [...]})."""
import json, sys
def rsi(v, p=14):
    g = l = 0
    for i in range(1, p + 1):
        ch = v[i] - v[i-1]; g += max(ch, 0); l += max(-ch, 0)
    ag, al = g / p, l / p
    for i in range(p + 1, len(v)):
        ch = v[i] - v[i-1]
        ag = (ag*(p-1) + max(ch, 0)) / p; al = (al*(p-1) + max(-ch, 0)) / p
    return 100 - 100 / (1 + ag/al) if al else 100
if __name__ == "__main__":
    d = json.load(open(sys.argv[1])); c = d["c"] if isinstance(d, dict) else d
    print(round(rsi(c), 1))
