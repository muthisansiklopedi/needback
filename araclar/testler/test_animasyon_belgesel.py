"""animasyon_belgesel.py ve animasyon_sahneler.py için hızlı duman testleri.

Gerçek Piper modeli gerekmez: testte sahte bir `piper` paketi kullanılır (kısa bip sesi üretir).
Gerekenler: Python 3, numpy, Pillow, pytest, ffmpeg/ffprobe ve DejaVu fontları.

Çalıştırma (depo kökünden):  python3 -m pytest araclar/testler -q
"""
import json, os, re, subprocess, sys, textwrap, wave
from pathlib import Path

import pytest

ARACLAR = Path(__file__).resolve().parent.parent
SAHNELER = ARACLAR / 'animasyon_sahneler.py'
BELGESEL = ARACLAR / 'animasyon_belgesel.py'


def sahne_listesi():
    """animasyon_sahneler.py içindeki SC sözlüğünden sahne adlarını okur."""
    kaynak = SAHNELER.read_text(encoding='utf-8')
    blok = re.search(r'^SC=\{(.*?)\}', kaynak, re.S | re.M).group(1)
    return re.findall(r"'(\w+)':sc_\w+", blok)


def kare_sayisi(mp4):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_frames',
                        '-show_entries', 'stream=nb_read_frames,width,height', '-of', 'json', str(mp4)],
                       capture_output=True, text=True, check=True)
    s = json.loads(r.stdout)['streams'][0]
    return int(s['nb_read_frames']), s['width'], s['height']


def sahne_uret(ad, cikti, T='0.12', fps='25', w='1920', h='1080'):
    subprocess.run([sys.executable, str(SAHNELER), ad, str(cikti), T, fps, w, h],
                   check=True, capture_output=True, text=True)


@pytest.mark.parametrize('ad', sahne_listesi())
def test_her_sahne_birkac_kare_uretir(ad, tmp_path):
    cikti = tmp_path / f'{ad}.mp4'
    # Sahneler 1920x1080 için çizildiği (sabit piksel ofsetleri) için o boyutta test edilir.
    sahne_uret(ad, cikti)            # 0.12 sn x 25 fps = 3 kare
    kare, w, h = kare_sayisi(cikti)
    assert (kare, w, h) == (3, 1920, 1080)


SAHTE_PIPER = textwrap.dedent('''
    import numpy as np
    class SynthesisConfig:
        def __init__(self, **kw): self.kw = kw
    class _Cfg: sample_rate = 16000
    class _Parca:
        def __init__(self, b): self.audio_int16_bytes = b
    class PiperVoice:
        config = _Cfg()
        @classmethod
        def load(cls, model): return cls()
        def synthesize(self, text, syn_config=None):
            n = int(16000 * 0.4)  # her cümle 0.4 sn bip
            t = np.arange(n) / 16000
            yield _Parca((np.sin(2 * np.pi * 440 * t) * 3000).astype(np.int16).tobytes())
''')


def test_belgesel_bastan_sona_video_uretir(tmp_path):
    # sahte piper paketi
    paket = tmp_path / 'sahte' / 'piper'
    paket.mkdir(parents=True)
    (paket / '__init__.py').write_text(SAHTE_PIPER)
    (paket / 'config.py').write_text('from piper import SynthesisConfig\n')

    narr = tmp_path / 'narr.json'
    narr.write_text(json.dumps({'test': [
        {'title': 'AÇILIŞ (HOOK)', 'paras': ['Birinci cümle. İkinci cümle!']},
        {'title': 'KAPANIŞ', 'paras': ['Son söz — VPN ve DNS.']},
    ]}, ensure_ascii=False), encoding='utf-8')

    out = tmp_path / 'cikti'
    # Sahne önbelleğini kısa (0.4 sn) döngülerle önceden doldur; betik bunları tekrar üretmez
    # ve -stream_loop ile döndürür. Böylece test 1080p'de birkaç saniyede biter.
    (out / '_scenes').mkdir(parents=True)
    for sc in ('hacker', 'kapanis'):
        sahne_uret(sc, out / '_scenes' / f'{sc}.mp4', T='0.4')

    env = dict(os.environ, PYTHONPATH=str(paket.parent))
    r = subprocess.run([sys.executable, str(BELGESEL), str(narr), 'test', 'Test Belgeseli',
                        'sahte.onnx', 'hacker,kapanis', str(out)],
                       capture_output=True, text=True, env=env)
    assert r.returncode == 0, r.stderr

    bilgi = json.loads(r.stdout.strip().splitlines()[-1])
    assert bilgi['bolum'] == 2 and bilgi['saniye'] > 3

    kare, w, h = kare_sayisi(out / 'video.mp4')
    assert (w, h) == (1920, 1080)
    assert kare >= 25 * 3  # en az 3 saniyelik kare

    with wave.open(str(out / 'ses.wav')) as wv:
        assert wv.getnframes() > 0
    ass = (out / 'sub.ass').read_text(encoding='utf-8')
    assert 'Birinci cümle.' in ass and 'AÇILIŞ' in ass and '(HOOK)' not in ass
    assert (out / 'header.png').exists()


def test_sahne_sayisi_uyusmazsa_hata_verir(tmp_path):
    narr = tmp_path / 'narr.json'
    narr.write_text(json.dumps({'k': [{'title': 'A', 'paras': ['x.']}]}), encoding='utf-8')
    paket = tmp_path / 'sahte' / 'piper'
    paket.mkdir(parents=True)
    (paket / '__init__.py').write_text(SAHTE_PIPER)
    (paket / 'config.py').write_text('from piper import SynthesisConfig\n')
    env = dict(os.environ, PYTHONPATH=str(paket.parent))
    r = subprocess.run([sys.executable, str(BELGESEL), str(narr), 'k', 'T', 'm.onnx',
                        'hacker,kapanis', str(tmp_path / 'o')], capture_output=True, text=True, env=env)
    assert r.returncode != 0 and 'scene_map' in r.stderr
