[English](README.md)

# Moskova'dan Ankara'ya iki şifreli telgraf, Mart 1921

Yusuf Kemal Bey başkanlığındaki Türk heyetinin Moskova Konferansı sırasında Ankara'ya gönderdiği iki şifreli telgrafın çözümü ve okuma taslağı. cyphersolver kataloğunda [12071](https://github.com/dbourdeau/cyphersolver/issues/4583) numaralı belge.

**Durum: taslak.** Metin kısmen okundu. Osmanlıca bilen bir uzman henüz kontrol etmedi.

- **Belge:** NARA RG 59, 861.00/8443, mikrofilm M316 rulo 40, kare 0891-0893. İstanbul'daki Amerikan Yüksek Komiserliği'nin telsizden aldığı kopyalar. Kare 0887-0888, Allen W. Dulles'ın 16 Mart 1921 tarihli ön yazısı.
- **Şifre:** Beşli rakam grupları. 1-2. ve 4-5. haneler birer harf, ortadaki hane dolgu. Bir kod ters çevrilince aynı harfi verir.
- **Yöntem:** Anahtar yalnızca şifreli metinden, Osmanlıca bir dil modeli ve benzetimli tavlama ile bulundu.

## Klasörler

| Klasör | İçerik |
|---|---|
| `scans` | Belgenin taramaları |
| `transcription` | Rakam grupları: `t` elle okunan, `o` OCR ile düzeltilen |
| `solution` | Anahtar, düzeltilmemiş ham çözüm, okuma ve çeviriler |
| `code` | Çözücü ve kontrol betikleri |
| `checks` | Kelime tamamlama testi ve sonuçları |

Betikler çalışma sırasında yazıldıkları gibi duruyor. Dosya yolları bu klasör düzenine henüz uyarlanmadı.

## Emek ve yapay zekâ

- **ogulcangul07:** belgenin seçimi, çalışmanın yönetimi, okumanın sorgulanması.
- **Anthropic Claude (Opus 5.5 ve 5.6):** transkripsiyon, anahtarın bulunması, okuma, çeviri ve kaynak taraması.
- **Google Gemini 4 Carbon:** şüpheli kelimelerde ve kelime tamamlama testinde ikinci okuyucu.

`checks/calib` içindeki test metinleri cyphersolver projesindeki aziz1922 (João Costa, CC BY 4.0) ve alifuad1921 (Craig Vander Galien) okumalarından alındı.
