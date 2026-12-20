import time
import pandas as pd
import yfinance as yf
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
import engine as E

app = FastAPI()
_c = {}


def cached(key, ttl, fn):
    t = _c.get(key)
    if t and time.time() - t[0] < ttl:
        return t[1]
    v = fn()
    _c[key] = (time.time(), v)
    return v


def _prices(codes):
    out, syms = {}, [c + ".JK" for c in codes]
    for i in range(0, len(syms), 40):
        chunk = syms[i:i + 40]
        try:
            d = yf.download(chunk, period="2y", interval="1d", group_by="ticker",
                            auto_adjust=False, progress=False, threads=True)
        except Exception:
            continue
        for s in chunk:
            try:
                x = d[s] if isinstance(d.columns, pd.MultiIndex) else d
                x = x[["Open", "High", "Low", "Close", "Volume"]].dropna()
                if len(x):
                    out[s[:-3]] = x
            except Exception:
                pass
    return out


def prices(codes):
    codes = tuple(sorted(codes))
    return cached(("p", codes), 900, lambda: _prices(codes))


def _ihsg():
    try:
        d = yf.download("^JKSE", period="2y", interval="1d", progress=False, auto_adjust=False)
        if isinstance(d.columns, pd.MultiIndex):
            d.columns = d.columns.get_level_values(0)
        d = d[["Open", "High", "Low", "Close", "Volume"]].dropna()
        return d if len(d) > 60 else None
    except Exception:
        return None


def ihsg():
    return cached("ihsg", 900, _ihsg)


ALL = [s[0] for s in E.STOCKS]


def _screen(mode):
    p, ih = prices(ALL), ihsg()
    if ih is None or not p:
        raise HTTPException(503, "Data pasar belum bisa diambil. Coba lagi beberapa menit lagi.")
    st = E.market_state(ih)
    sec = E.sector_returns(p)
    rows = [r for k, df in p.items()
            if (r := E.analyze(k, df, mode, st, sec.get(E.META[k]["sektor"], 0), ih))]
    rows.sort(key=lambda r: -r["prob"])
    return {"mode": mode, "state": st, "rows": rows}


@app.get("/api/screen")
def screen(mode: str = "Swing"):
    if mode not in E.MODES:
        raise HTTPException(400, "Mode tidak dikenal")
    return cached(("s", mode), 900, lambda: _screen(mode))


@app.get("/api/plan")
def plan(code: str, mode: str = "Swing"):
    code = code.upper().strip()
    p, ih = prices([code]), ihsg()
    if code not in p or ih is None:
        raise HTTPException(404, "Kode saham tidak ditemukan atau data belum tersedia.")
    sec = E.sector_returns(prices(ALL))
    r = E.analyze(code, p[code], mode, E.market_state(ih),
                  sec.get(E.META.get(code, {}).get("sektor"), 0), ih)
    if not r:
        raise HTTPException(404, "Data kurang atau saham kurang likuid.")
    return r


@app.get("/api/last")
def last(codes: str):
    cs = [c.strip().upper() for c in codes.split(",") if c.strip()]
    p = prices(cs)
    return {c: float(p[c].Close.iloc[-1]) for c in cs if c in p}


@app.get("/api/stocks")
def stocks():
    p = prices(ALL)
    out = []
    for k, n, s, g in E.STOCKS:
        df = p.get(k)
        la = ch = None
        if df is not None and len(df) > 1:
            la = float(df.Close.iloc[-1]); ch = (la / float(df.Close.iloc[-2]) - 1) * 100
        out.append({"kode": k, "nama": n, "sektor": s, "group": g, "harga": la, "chg": ch})
    return out


app.mount("/", StaticFiles(directory=".", html=True), name="static")
