# Animasyonlu belgesel üretici (`animasyon_belgesel.py`)

Bir anlatım metnini (narr JSON) baştan sona animasyonlu videoya çevirir: Piper ile Türkçe
seslendirme, her bölüm için kodla çizilen canlandırmalı sahne, üstte MAZGAL bandı ve
cümle cümle zamanlanmış altyazı. Dış servis veya kredi kullanmaz, her şey yerelde çalışır.

## Gereksinimler

- Python 3 ve paketler: `pip install numpy pillow piper-tts`
- `ffmpeg` (libx264 ve altyazı için libass destekli; Ubuntu/Debian'daki standart paket yeterli)
- DejaVu fontları: `/usr/share/fonts/truetype/dejavu/` (Debian/Ubuntu: `apt install fonts-dejavu-core`)
- Türkçe Piper sesi: `tr_TR-dfki-medium.onnx` ve yanındaki `.onnx.json` dosyası
  ([Piper ses listesi](https://huggingface.co/rhasspy/piper-voices/tree/main/tr/tr_TR/dfki/medium))

## Çalıştırma

```bash
python3 araclar/animasyon_belgesel.py <narr.json> <anahtar> "<Başlık>" <ses.onnx> <sahne_listesi> <cikti_klasoru>
```

Örnek (Wi-Fi belgeseli, 8 bölüm, bu yüzden 8 sahne adı):

```bash
python3 araclar/animasyon_belgesel.py icerikler/narr_wifi.json b1 "MİT Wi-Fi Casusluk Operasyonu" \
  ~/piper/tr_TR-dfki-medium.onnx \
  operasyon,arac,haritalama,hedef,hacker,korunma,yorum,kapanis \
  cikti/wifi
```

- **narr.json**: `{"<anahtar>": [{"title": "BÖLÜM ADI", "paras": ["paragraf", ...]}, ...]}` biçiminde.
  Başlıktaki `(HOOK)` etiketi ekranda gösterilmez.
- **sahne_listesi**: Her bölüm için bir sahne adı, virgülle ayrık. Sayı bölüm sayısına eşit olmalı,
  yoksa betik `scene_map ... != bölüm ...` hatasıyla durur.
- **Başlık**: Şimdilik videoya yazılmıyor, kayıt için verilir.

Çıktı klasöründe `video.mp4` (1920x1080, 25 fps), `ses.wav`, `sub.ass`, `header.png` ve
sahne önbelleği `_scenes/` oluşur. Bitince betik süre ve boyutu JSON olarak yazar.

Kullanılabilir sahneler: `arac operasyon haritalama hedef hacker korunma yorum kapanis dron
avcidron jet fabrika kure usb fidye kripto telefon sebeke`. Tek bir sahneye bakmak için:

```bash
python3 araclar/animasyon_sahneler.py hacker deneme.mp4      # 8 sn, 1920x1080 döngü
```

## Yeni sahne ekleme

1. `animasyon_sahneler.py` içine `def sc_<ad>(d, ph):` fonksiyonu yazın. `d` bir PIL
   `ImageDraw` (RGBA), `ph` 0 ile 2π arasında dönen faz. Hareketi `math.sin(ph)` gibi
   periyodik ifadelerle kurun ki döngü dikişsiz olsun.
2. Sahneyi üstteki ~175 px (başlık bandı) ile alttaki altyazı alanının (`GY` zemin çizgisinin
   altı) arasında tutun. Hazır yardımcılar: `ground`, `rings`, `wifi`, `field`; renkler `GREEN`,
   `ORANGE`, `STEEL`. Ölçüler 1920x1080 için yazılmıştır.
3. Fonksiyonu dosyanın sonundaki `SC` sözlüğüne `'<ad>': sc_<ad>` olarak ekleyin ve
   dosyanın başındaki "Sahneler:" listesine yazın.
4. `python3 araclar/animasyon_sahneler.py <ad> deneme.mp4` ile kontrol edin, sonra sahne
   listesinde kullanın.

Not: Sahneler `<cikti_klasoru>/_scenes/<ad>.mp4` olarak önbelleğe alınır. Var olan bir sahneyi
değiştirdiyseniz o dosyayı silin, yoksa eski hali kullanılır.

## Test

```bash
pip install pytest
python3 -m pytest araclar/testler -q
```

Testler her sahneden birkaç kare üretir ve kısa bir belgeseli baştan sona çıkarır. Piper modeli
gerekmez (testte sahte bir ses üretici kullanılır), sadece `ffmpeg` ve fontlar lazım. Yaklaşık 10 saniye sürer.
Yeni eklenen sahneler `SC` sözlüğünden otomatik okunduğu için ayrıca test yazmaya gerek yok.
