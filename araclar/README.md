# Mazgal üretim araçları

Senaryolardan seslendirme metni, sahne promptu, altyazı (.srt) ve yayın sayfası üreten betikler.
`*2.py` / `template2.html` dosyaları Paket 2 içindir. Python 3 ve `pip install markdown` gerekir.

1. `python3 extract2.py narr2.json` — senaryolardan anlatım metnini çıkarır
2. `python3 gen2.py` — zaman kodlarını hesaplar, `uretim/` dosyalarını yazar
3. `python3 build2.py <paket klasörü> cikti.html template2.html` — tek sayfalık HTML üretir

Not: `extract*.py` / `gen*.py` içindeki dosya yolları bu oturumdaki konuma göre yazılmıştır; başka yerde çalıştırırken yolları güncelleyin.

## Animasyonlu belgesel (`animasyon_belgesel.py` + `animasyon_sahneler.py`)

- `python3 animasyon_belgesel.py <narr.json> <key> "<Başlık>" <piper.onnx> <sahne,listesi> <çıktı> [dikey]`
  - `dikey` → 1080x1920 (Reels/Shorts). Yoksa 1920x1080.
  - Ses modeli yerine `-` verilirse sessiz önizleme üretilir (sahne/kurgu kontrolü için).
- Tek sahneden örnek kare: `python3 animasyon_sahneler.py kablo kare.png 8 25 1080 1920`
- "İnternetin Bilinmeyen Hikâyeleri" sahneleri: `kablo` (okyanus altı fiber), `veri` (veri merkezi),
  `webkamera` (Cambridge kahve makinesi, 1991), `solucan` (ağda yayılan solucan), `hata404`, `buzdagi` (yüzey/derin/karanlık web).
