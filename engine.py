import math
import numpy as np
import pandas as pd

# (kode, nama, sektor, group). Tambah saham lain di sini kapan saja.
STOCKS = [
    ("BBCA", "Bank Central Asia", "Keuangan", "Djarum"),
    ("BBRI", "Bank Rakyat Indonesia", "Keuangan", "BUMN"),
    ("BMRI", "Bank Mandiri", "Keuangan", "BUMN"),
    ("BBNI", "Bank Negara Indonesia", "Keuangan", "BUMN"),
    ("BRIS", "Bank Syariah Indonesia", "Keuangan", "BUMN"),
    ("BBTN", "Bank Tabungan Negara", "Keuangan", "BUMN"),
    ("ARTO", "Bank Jago", "Keuangan", "Lainnya"),
    ("TLKM", "Telkom Indonesia", "Infrastruktur", "BUMN"),
    ("MTEL", "Dayamitra Telekomunikasi", "Infrastruktur", "BUMN"),
    ("TOWR", "Sarana Menara Nusantara", "Infrastruktur", "Djarum"),
    ("ISAT", "Indosat Ooredoo Hutchison", "Infrastruktur", "Lainnya"),
    ("EXCL", "XL Axiata", "Infrastruktur", "Lainnya"),
    ("JSMR", "Jasa Marga", "Infrastruktur", "BUMN"),
    ("PGAS", "Perusahaan Gas Negara", "Energi", "BUMN"),
    ("ASII", "Astra International", "Industrial", "Astra"),
    ("UNTR", "United Tractors", "Industrial", "Astra"),
    ("AALI", "Astra Agro Lestari", "Barang Konsumen Primer", "Astra"),
    ("AUTO", "Astra Otoparts", "Barang Konsumen Non-Primer", "Astra"),
    ("INDF", "Indofood Sukses Makmur", "Barang Konsumen Primer", "Salim"),
    ("ICBP", "Indofood CBP", "Barang Konsumen Primer", "Salim"),
    ("LSIP", "PP London Sumatra", "Barang Konsumen Primer", "Salim"),
    ("ADRO", "Alamtri Resources (Adaro)", "Energi", "Adaro"),
    ("ADMR", "Adaro Minerals", "Energi", "Adaro"),
    ("PTBA", "Bukit Asam", "Energi", "BUMN"),
    ("ITMG", "Indo Tambangraya Megah", "Energi", "Lainnya"),
    ("BUMI", "Bumi Resources", "Energi", "Bakrie"),
    ("BRMS", "Bumi Resources Minerals", "Bahan Baku", "Bakrie"),
    ("ENRG", "Energi Mega Persada", "Energi", "Bakrie"),
    ("DEWA", "Darma Henwa", "Energi", "Bakrie"),
    ("MEDC", "Medco Energi", "Energi", "Medco"),
    ("AKRA", "AKR Corporindo", "Energi", "Lainnya"),
    ("ANTM", "Aneka Tambang", "Bahan Baku", "BUMN"),
    ("TINS", "Timah", "Bahan Baku", "BUMN"),
    ("INCO", "Vale Indonesia", "Bahan Baku", "Lainnya"),
    ("MDKA", "Merdeka Copper Gold", "Bahan Baku", "Merdeka"),
    ("MBMA", "Merdeka Battery Materials", "Bahan Baku", "Merdeka"),
    ("NCKL", "Trimegah Bangun Persada", "Bahan Baku", "Harita"),
    ("BRPT", "Barito Pacific", "Bahan Baku", "Barito"),
    ("TPIA", "Chandra Asri Pacific", "Bahan Baku", "Barito"),
    ("BREN", "Barito Renewables", "Energi", "Barito"),
    ("SMGR", "Semen Indonesia", "Bahan Baku", "BUMN"),
    ("INTP", "Indocement", "Bahan Baku", "Lainnya"),
    ("INKP", "Indah Kiat Pulp & Paper", "Bahan Baku", "Sinarmas"),
    ("TKIM", "Pabrik Kertas Tjiwi Kimia", "Bahan Baku", "Sinarmas"),
    ("SMAR", "Smart Tbk", "Barang Konsumen Primer", "Sinarmas"),
    ("DSSA", "Dian Swastatika Sentosa", "Energi", "Sinarmas"),
    ("BSDE", "Bumi Serpong Damai", "Properti", "Sinarmas"),
    ("CTRA", "Ciputra Development", "Properti", "Ciputra"),
    ("SMRA", "Summarecon Agung", "Properti", "Summarecon"),
    ("PWON", "Pakuwon Jati", "Properti", "Pakuwon"),
    ("LPKR", "Lippo Karawaci", "Properti", "Lippo"),
    ("SILO", "Siloam Hospitals", "Kesehatan", "Lippo"),
    ("MIKA", "Mitra Keluarga", "Kesehatan", "Lainnya"),
    ("KLBF", "Kalbe Farma", "Kesehatan", "Kalbe"),
    ("SIDO", "Sido Muncul", "Kesehatan", "Lainnya"),
    ("UNVR", "Unilever Indonesia", "Barang Konsumen Primer", "Unilever"),
    ("MYOR", "Mayora Indah", "Barang Konsumen Primer", "Mayora"),
    ("HMSP", "HM Sampoerna", "Barang Konsumen Primer", "Philip Morris"),
    ("GGRM", "Gudang Garam", "Barang Konsumen Primer", "Gudang Garam"),
    ("CPIN", "Charoen Pokphand Indonesia", "Barang Konsumen Primer", "Charoen Pokphand"),
    ("JPFA", "Japfa Comfeed", "Barang Konsumen Primer", "Japfa"),
    ("AMRT", "Sumber Alfaria Trijaya", "Barang Konsumen Primer", "Djarum"),
    ("MIDI", "Midi Utama Indonesia", "Barang Konsumen Primer", "Djarum"),
    ("ACES", "Aspirasi Hidup Indonesia", "Barang Konsumen Non-Primer", "Kawan Lama"),
    ("MAPI", "Mitra Adiperkasa", "Barang Konsumen Non-Primer", "MAP"),
    ("ERAA", "Erajaya Swasembada", "Barang Konsumen Non-Primer", "Erajaya"),
    ("MNCN", "Media Nusantara Citra", "Barang Konsumen Non-Primer", "MNC"),
    ("EMTK", "Elang Mahkota Teknologi", "Teknologi", "Emtek"),
    ("SCMA", "Surya Citra Media", "Barang Konsumen Non-Primer", "Emtek"),
    ("GOTO", "GoTo Gojek Tokopedia", "Teknologi", "Lainnya"),
    ("BUKA", "Bukalapak", "Teknologi", "Lainnya"),
]

META = {k: {"nama": n, "sektor": s, "group": g} for k, n, s, g in STOCKS}

# Tempat mengisi sentimen berita/hype per sektor secara manual (-5 s.d. +5).
# Contoh: NEWS_BOOST = {"Energi": 3, "Properti": -2}
NEWS_BOOST = {}

MODES = {
    "Harian": dict(tf="D1 (candle harian), 1-3 hari", lb=10, slm=1.5, rr=1.5, weekly=False, hor=3),
    "Swing": dict(tf="D1 (candle harian), 1-4 minggu", lb=30, slm=2.0, rr=2.5, weekly=False, hor=10),
    "Investasi": dict(tf="W1 (candle mingguan), 3-12 bulan", lb=26, slm=2.5, rr=3.0, weekly=True, hor=12),
}
N_POS = {"Bullish": 3, "Sideways": 4, "Bearish": 5}
INVEST = {"Bullish": 1.0, "Sideways": 0.8, "Bearish": 0.6}


def tick(p):
    if p < 200: return 1
    if p < 500: return 2
    if p < 2000: return 5
    if p < 5000: return 10
    return 25


def rnd(p):
    t = tick(p)
    return float(round(round(p / t) * t, 2))


def rsi(c, n=14):
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    rs = up / dn.replace(0, np.nan)
    return (100 - 100 / (1 + rs)).fillna(50)


def atr(df, n=14):
    pc = df.Close.shift(1)
    tr = pd.concat([df.High - df.Low, (df.High - pc).abs(), (df.Low - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()


def prep(df, weekly):
    if not weekly:
        return df
    return df.resample("W").agg({"Open": "first", "High": "max", "Low": "min",
                                 "Close": "last", "Volume": "sum"}).dropna()


def market_state(ihsg):
    c = ihsg.Close
    e20, e50 = c.ewm(span=20).mean().iloc[-1], c.ewm(span=50).mean().iloc[-1]
    if c.iloc[-1] > e50 and e20 > e50: return "Bullish"
    if c.iloc[-1] < e50 and e20 < e50: return "Bearish"
    return "Sideways"


def sector_returns(prices):
    d = {}
    for k, df in prices.items():
        if k in META and len(df) > 21:
            d.setdefault(META[k]["sektor"], []).append(df.Close.iloc[-1] / df.Close.iloc[-21] - 1)
    return {s: sum(v) / len(v) for s, v in d.items()}


def analyze(kode, raw, mode, mstate, sec_ret, ihsg_raw):
    m = MODES[mode]
    df = prep(raw, m["weekly"])
    if len(df) < 55:
        return None
    c, h, l, v = df.Close, df.High, df.Low, df.Volume
    last = float(c.iloc[-1])
    if last <= 0 or last * float(v.tail(20).mean()) < 1e9:   # filter saham tidak likuid
        return None
    e20 = float(c.ewm(span=20).mean().iloc[-1]); e50 = float(c.ewm(span=50).mean().iloc[-1])
    r = float(rsi(c).iloc[-1]); a = float(atr(df).iloc[-1])
    if not math.isfinite(a) or a <= 0:
        return None
    vavg = float(v.iloc[-21:-1].mean())
    vr = float(v.iloc[-1]) / vavg if vavg > 0 else 1.0
    lb = m["lb"]
    hi_prev = float(h.iloc[-lb - 1:-1].max()); hi = float(h.iloc[-lb:].max()); lo = float(l.iloc[-lb:].min())

    # ---- Jenis setup
    if last >= hi_prev * 0.985 and vr > 1.2 and e20 > e50: jenis = "Breakout"
    elif r < 40 and last <= lo * 1.06: jenis = "Reversal"
    elif e20 > e50 and last > e20: jenis = "Kelanjutan kenaikan"
    elif e20 > e50: jenis = "Pullback tren naik"
    else: jenis = "Konsolidasi / lemah"

    # ---- Entry dari area POI (support, fibonacci, EMA)
    fib382 = hi - 0.382 * (hi - lo); fib618 = hi - 0.618 * (hi - lo)
    if jenis == "Breakout":
        entry = last if last >= hi_prev else hi_prev * 1.005
        poi = "Tembus resisten %s" % rnd(hi_prev)
    else:
        cands = {"Support": lo, "Fib 0.618": fib618} if jenis == "Reversal" else \
                {"Support": lo, "Fib 0.382": fib382, "Fib 0.618": fib618, "EMA20": e20, "EMA50": e50}
        valid = {k: x for k, x in cands.items() if x <= last * 1.001 and last - x <= 2.5 * a}
        if valid:
            poi, entry = max(valid.items(), key=lambda kv: kv[1])
            poi = "%s (%s)" % (poi, rnd(entry))
        else:
            poi, entry = "Harga pasar", last

    # ---- Stop loss & take profit
    sl = entry - m["slm"] * a
    if lo < entry: sl = min(sl, lo - 0.25 * a)
    sl = max(sl, entry - 3.5 * a)
    entry, sl = rnd(entry), rnd(sl)
    if sl >= entry: sl = rnd(entry - a)
    risk = entry - sl
    if risk <= 0: return None
    tp = rnd(entry + m["rr"] * risk)
    rr = round((tp - entry) / risk, 1)

    # ---- Probabilitas (skor heuristik, BUKAN kepastian)
    why = []
    p = 50.0
    s = {"Bullish": 6, "Bearish": -8}.get(mstate, 0); p += s
    why.append("IHSG %s (%+d)" % (mstate, s))
    s = 6 if e20 > e50 else -6; p += s; why.append("Tren EMA20/50 %s (%+d)" % ("naik" if s > 0 else "turun", s))
    s = 3 if last > e50 else -3; p += s
    if 45 <= r <= 65: s = 4
    elif r > 75: s = -6
    elif r < 30: s = 2
    else: s = 0
    p += s; why.append("RSI %.0f (%+d)" % (r, s))
    s = 5 if vr > 1.5 else 2 if vr > 1.1 else -3 if vr < 0.7 else 0
    p += s; why.append("Volume %.1fx rata-rata (%+d)" % (vr, s))
    s = {"Breakout": 5, "Kelanjutan kenaikan": 3, "Pullback tren naik": 3, "Reversal": 0}.get(jenis, -6)
    p += s; why.append("Setup %s (%+d)" % (jenis, s))
    s = 4 if sec_ret > 0.03 else -4 if sec_ret < -0.03 else 0
    p += s; why.append("Momentum sektor 1 bln %.1f%% (%+d)" % (sec_ret * 100, s))
    h_ = c.shift(-m["hor"]) > c
    hist_up = float(h_.iloc[:-m["hor"]].mean())
    s = round((hist_up - 0.5) * 20); p += s
    why.append("Kebiasaan saham: naik %.0f%% dari waktu (%+d)" % (hist_up * 100, s))
    try:
        ih = prep(ihsg_raw, m["weekly"]).Close.pct_change()
        x = pd.concat([c.pct_change(), ih], axis=1).dropna().tail(60)
        corr = float(x.iloc[:, 0].corr(x.iloc[:, 1]))
    except Exception:
        corr = 0.0
    if corr > 0.5 and mstate != "Sideways":
        s = 3 if mstate == "Bullish" else -3
        p += s; why.append("Korelasi IHSG %.2f (%+d)" % (corr, s))
    meta = META.get(kode, {"nama": kode, "sektor": "Lainnya", "group": "Lainnya"})
    nb = NEWS_BOOST.get(meta["sektor"], 0)
    if nb: p += nb; why.append("Sentimen berita sektor (%+d)" % nb)
    prob = int(round(min(88, max(25, p))))

    return dict(kode=kode, nama=meta["nama"], sektor=meta["sektor"], group=meta["group"],
                jenis=jenis, mode=mode, tf=m["tf"], entry=entry, sl=sl, tp=tp, rr=rr,
                prob=prob, last=rnd(last), poi=poi, alasan=" | ".join(why))


def allocate(rows, cash, mstate, cap=0.4):
    """Bagi modal ke saham terpilih berdasarkan probabilitas."""
    if not rows: return []
    tot = sum(r["prob"] for r in rows)
    w = [r["prob"] / tot for r in rows]
    for _ in range(3):
        w = [min(x, cap) for x in w]; s = sum(w); w = [x / s for x in w]
    budget = cash * INVEST[mstate]
    out = []
    for r, x in zip(rows, w):
        lot = int((budget * x) // (r["entry"] * 100))
        cost = lot * 100 * r["entry"]
        out.append({**r, "alloc": round(cost / cash * 100, 1) if cash else 0, "lot": lot,
                    "cost": cost, "risk_rp": lot * 100 * (r["entry"] - r["sl"])})
    return out
