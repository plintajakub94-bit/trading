"""Darmowe dane rynkowe: funding, open interest, long/short (OKX) i Fear & Greed (alternative.me).
Binance (fapi.binance.com) blokuje lokalizację serwera, więc używamy OKX.
CoinGlass: klucz zapisany w środowisku, ale plan nie obejmuje API ("Upgrade plan").
Użycie: python3 charts/dane.py
"""
import json, urllib.request

OKX = "https://www.okx.com/api/v5"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)

def main():
    print("== Funding OKX (na 8h)")
    for inst in ("BTC-USDT-SWAP", "BTC-USD-SWAP", "ETH-USDT-SWAP", "ETH-USD-SWAP"):
        d = get(f"{OKX}/public/funding-rate?instId={inst}")["data"][0]
        fr = float(d["fundingRate"]) * 100
        ocena = "dodatni (longi płacą)" if fr > 0.01 else "ujemny (shorty płacą)" if fr < 0 else "neutralny"
        print(f"  {inst:14s} {fr:+.4f}%  -> {ocena}")
    print("== Open interest OKX (USD)")
    for inst in ("BTC-USDT-SWAP", "ETH-USDT-SWAP"):
        d = get(f"{OKX}/public/open-interest?instType=SWAP&instId={inst}")["data"][0]
        print(f"  {inst:14s} {float(d['oiUsd'])/1e9:.2f} mld $")
    print("== Long/short (konta) OKX, 1H")
    for ccy in ("BTC", "ETH"):
        d = get(f"{OKX}/rubik/stat/contracts/long-short-account-ratio?ccy={ccy}&period=1H")["data"]
        print(f"  {ccy}: teraz {d[0][1]}, 24h temu {d[min(24, len(d)-1)][1]}")
    print("== Fear & Greed (alternative.me)")
    for x in get("https://api.alternative.me/fng/?limit=7")["data"]:
        print(f"  {x['value']:>3} {x['value_classification']}")

if __name__ == "__main__":
    main()
