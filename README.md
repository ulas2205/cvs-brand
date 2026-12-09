# CvS Software — Marka Kimliği

**CvS Software**, aşağıdaki ürünlerin çatı markasıdır:

| Ürün | Platform | Açıklama |
|---|---|---|
| **Perde** | Linux / Windows | Tor · WireGuard · I2P · DNSCrypt masaüstü istemcisi |
| **Perde Mobile** | Android | Perde'nin mobil karşılığı (`com.prt.perde`) |
| **ClipSync** | Android / Windows | Pano Paylaş — dosya senkronizasyonu (`com.prt.clipsync`) |
| **SimpleCrypto** | Android | AES-256-GCM dosya/ klasör şifreleme (`com.prt.simplecrypto`) |

---

## 1. Çatı markası — "CvS Software"

**Dosya:** `cvs-software-logo.svg`

Yazılım evi kimliği: tek kalemde **CvS** monogramı (monoline / terminal hissi).
Derin indigo zemin + beyaz `C`/`S` + turkuaz `v` vurgusu.

- **Kullanım:** GitHub profil fotoğrafı, README başlıkları, genel marka kullanımı,
  web sitesi, e-posta imzası.
- **PNG çıktılar:** `assets/cvs-software-logo-{256,512,1024}.png`

## 2. Ürün işareti — "Perde"

**Dosya:** `cvs-logo.svg` (zeminli) ve `cvs-mark.svg` (saydam, uygulama ikonu için)

Konsept: **açılan perde** — iki perde paneli arkasından altın bir ışık huzmesi.
Perde = Perde uygulamalarının ana sembolü; ışık = şeffaflık.

- **Kullanım:** Perde Mobile + Perde Linux uygulama ikonları, widget zeminleri.
- **Renkler:**
  - Zemin indigo `#1E2866` → `#121940` → `#070A1C`
  - Perde turkuazı `#0B7F9B` / `#13AFC4` / `#41DCE6`
  - Işık altını `#FFF0CE` / `#FFC978` / `#F0962A`
  - Vurgu turkuazı `#7BF0F7` → `#17B3C8`

## 3. İkon üretimi

```bash
tools/make-icons.py <uygulama-kok>/src/main   # Perde Mobile
tools/make-icons.py <clip-sync>/android        # ClipSync
```

Araç şunları üretir:
- `mipmap-anydpi-v26/ic_launcher.xml` + `ic_launcher_round.xml` (adaptive)
- `mipmap-<density>/ic_launcher_foreground.png` (mark, saydam)
- `mipmap-<density>/ic_launcher.png` (kare, zeminli)
- `mipmap-<density>/ic_launcher_round.png` (daire maskesi)
- `drawable/ic_launcher_background.xml` (gradyan zemin)

## 4. İsim çakışması notu

"CvS" adı aşağıdaki markalarla çakışıyor ve **bilinçli olarak** farklı bir
görsel kimlik seçildi:

| Marka | Alan | Görsel kimlik |
|---|---|---|
| CVS Health / CVS Pharmacy | ABD eczacılık | Kırmızı `#CC0000` + siyah/beyaz |
| CVS = Concurrent Versions System | Yazılım (SVT öncüsü) | Sade yazı markası |
| cvs.fr | FR seyahat | Sıcak turuncu/kırmızı tonları |
| CVS Ingénierie / CVS visserie | FR mühendislik / vida | Çeşitli |

Bu nedenle **kırmızı ve turuncu paletten kaçınılmış**, indigo + turkuaz +
altın seçilmiştir.

> **Not:** Bu bir hukuki inceleme değildir. Ticari kullanım öncesinde
> TURKPATENT / EUIPO / USPTO taraması yapılması önerilir.

---

Copyright © 2026 Ulaş Çavuşoğlu. CvS Software — tüm hakları saklıdır.
