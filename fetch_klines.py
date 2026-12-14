"""Binance herkese açık 4h mum verisini indirir (API anahtarı gerekmez)."""
import csv, time, json, urllib.request, datetime as dt

SYMBOLS = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT"]
INTERVAL, STEP = "4h", 4 * 3600 * 1000
START = int(dt.datetime(2018, 1, 1, tzinfo=dt.timezone.utc).timestamp() * 1000)
URL = "https://api.binance.com/api/v3/klines?symbol={}&interval={}&startTime={}&limit=1000"

def get(url):
    for i in range(5):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            print("tekrar", i, e); time.sleep(2 ** i)
    raise RuntimeError(url)

now = int(time.time() * 1000)
for sym in SYMBOLS:
    rows, start = {}, START
    while True:
        data = get(URL.format(sym, INTERVAL, start))
        if not data: break
        for k in data:
            if k[6] < now:  # yalnızca kapanmış mumlar
                rows[k[0]] = [k[0], k[1], k[2], k[3], k[4], k[5], k[6], k[7], k[8]]
        if len(data) < 1000: break
        start = data[-1][0] + STEP
        time.sleep(0.25)
    keys = sorted(rows)
    gaps = [(a, b) for a, b in zip(keys, keys[1:]) if b - a != STEP]
    with open(f"{sym}_4h.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["open_time_ms", "open", "high", "low", "close", "volume", "close_time_ms", "quote_volume", "trades"])
        w.writerows(rows[k] for k in keys)
    fmt = lambda ms: dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).strftime("%Y-%m-%d %H:%M")
    print(f"{sym}: {len(keys)} satır, {fmt(keys[0])} → {fmt(keys[-1])} UTC, boşluk: {len(gaps)}")
    for a, b in gaps:
        print(f"   boşluk {fmt(a)} → {fmt(b)} ({(b - a) // STEP - 1} mum eksik)")
