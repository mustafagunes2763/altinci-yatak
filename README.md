# Altıncı Yatak

Karlı bir kış yarıyılında, Erzurum'da bir öğrenci yurdunda geçen, birinci şahıs 3D hikâye oyunu. Tarayıcıda çalışır, telefona uygulama gibi yüklenir, internetsiz oynanır.

![Yurdun danışması](simge/ekran-5.jpg)

Kasımda ek yerleştirmeyle yurda geliyorsun. Oda 412'de boş görünen altıncı yatak sana veriliyor. Oda arkadaşların orasının boş olmadığını söylüyor. Eski sahibine ne olduğunu ve bunun asansörle ilgisini sen çözüyorsun.

- Yaklaşık 45 dakika, 24 sahne, 5 son
- 209 seslendirilmiş Türkçe replik
- Oda, koridor, danışma, yemekhane, asansör, müdür odası ve bahçe
- Sahne başlarında otomatik kayıt

| Yemekhane | Elektrik kesilince |
|---|---|
| ![Yemekhane](simge/ekran-3.jpg) | ![Karanlık koridor](simge/ekran-4.jpg) |

## Telefona yükleme

1. Oyunun adresini aç.
2. Menüdeki **Yükle** düğmesine dokun. iPhone'da Safari'de Paylaş, sonra **Ana Ekrana Ekle**.
3. Menüde "Oyunun tamamı indi" yazısını gör (yaklaşık 34 MB). Bundan sonra internet gerekmez.

## Kontroller

| | Dokunmatik | Klavye ve fare |
|---|---|---|
| Yürü | Ekranın solunu sürükle | W A S D |
| Bak | Ekranın sağını sürükle | Fare |
| Etkileşim | Beliren düğme | E |

## Bilgisayarda çalıştırma

Derleme adımı yok. Klasörde bir sunucu aç, sonra `http://localhost:8000` adresine git:

```
python3 -m http.server 8000
```

## Değişiklik yaptıktan sonra

Yayından önce bunu çalıştır. Dosya listesini yeniler, yüklü oyunlar da yeni sürümü böylece görür:

```
python3 uretim/surum.py
```

## Klasörler

| Klasör | İçinde ne var |
|---|---|
| `js/` | Oyun kodu. Hikâye `hikaye.js`, belgeler `belgeler.js` |
| `lvl/`, `lm/`, `tex/` | Mekânlar, pişirilmiş ışık haritaları, dokular |
| `ch/` | Karakterler |
| `ses/` | Konuşma, efekt ve müzik paketleri |
| `uretim/` | Mekânları, karakterleri ve sesleri üreten betikler (yolları kendi bilgisayarına göre düzenlemen gerekir) |

`sw.js` üretilen dosyadır, elle değiştirme; kalıbı `sw.kalip.js`.

## Kaynaklar

| Ne | Kaynak | Lisans |
|---|---|---|
| 3D motor | [three.js](https://threejs.org) | MIT |
| Karakterler | [ara3d](https://www.npmjs.com/package/ara3d), MakeHuman verisi | Kod MIT, veri CC0 |
| Karakter hareketleri | CMU Graphics Lab Motion Capture Database | Serbest kullanım |
| Dokular ve bazı eşyalar | [Poly Haven](https://polyhaven.com), [ambientCG](https://ambientcg.com) | CC0 |
| Ses efektleri | [Kenney](https://kenney.nl), OpenGameArt'taki CC0 sesler | CC0 |
| Konuşmalar | [Supertonic 3](https://huggingface.co/Supertone/supertonic-3) ile yapay zekâ üretimi | OpenRAIL-M |
| Yazı tipleri | Barlow, Barlow Condensed, Caveat | OFL |

Müzik ve mekânlar bu oyun için üretildi.

Akçatepe Öğrenci Yurdu ve oyundaki herkes kurgudur. Oyunun Kredi ve Yurtlar Genel Müdürlüğüyle bir bağı yoktur.
