# ai-trader-data

Binance herkese açık 4 saatlik (4h) mum verisi — `api/v3/klines`, API anahtarı yok.
Kolonlar: `open_time_ms,open,high,low,close,volume,close_time_ms,quote_volume,trades` (zamanlar UTC, milisaniye).
Yalnızca kapanmış mumlar; tekrar eden satır yok. Yeniden üretmek için: `python fetch_klines.py`.

Bilinen boşluklar: 2018–2020 arasındaki Binance bakım kesintileri (BTC/ETH/BNB'de 8, XRP'de 7 boşluk; SOL'da yok). Bu saatlerde borsada işlem olmadığı için veri yok; doldurulmadı.
