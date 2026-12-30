[English](README.md)

# Moskova'dan Ankara'ya iki şifreli telgraf, Mart 1921

Yusuf Kemal Bey başkanlığındaki Türk heyetinin Moskova Konferansı sırasında Ankara'ya gönderdiği iki şifreli telgrafın çözümü ve okunuşu. cyphersolver kataloğunda [12071](https://github.com/dbourdeau/cyphersolver/issues/4583) numaralı belge.

**Durum: anahtar bulundu, metin kısmen okundu.** 9 Mart telgrafının yaklaşık 300 kelimesinden 211'i (%70,3), yaklaşık 14 Mart tarihli telgrafın yaklaşık 111 kelimesinden 91'i (%82,0) yalnız anahtardan harfi harfine çıkıyor. Osmanlıca bilen bir uzman henüz kontrol etmedi.

- **Belge:** NARA RG 59, 861.00/8443, mikrofilm M316 rulo 40, kare 0891-0893. İstanbul'daki Amerikan Yüksek Komiserliği'nin telsizden aldığı kopyalar. Kare 0887-0888, Allen W. Dulles'ın 16 Mart 1921 tarihli ön yazısı.
- **Şifre:** Beşli rakam grupları. 1-2. ve 4-5. haneler birer harf, ortadaki hane dolgu. Bir kod ters çevrilince aynı harfi verir.
- **Yöntem:** Anahtar yalnızca şifreli metinden, Osmanlıca bir dil modeli ve benzetimli tavlama ile bulundu.
- **Sınama:** Anahtar yalnız A telgrafından yeniden çıkarıldı ve hiç değiştirilmeden B telgrafına uygulandı. B'de okunan 91 kelimenin 67'sini kendi yerinde harfi harfine verdi. Harfleri karıştırılmış 300 anahtarın en iyisi 1 kelimede, yalnız benzer sıklıktaki kodları karıştırılmış 300 anahtarın en iyisi 4 kelimede kaldı.

**Basılı kaynakla karşılaştırma.** Çözümden sonra, 9 Mart telgrafının bir cümlesi 2014'te yayımlanan bir Ankara Dışişleri raporunda neredeyse aynen bulundu (Usta ve Akal, *Atatürk Yolu* 54, [s. 237](https://dergipark.org.tr/tr/download/article-file/618749)). Tek fark son kelimenin zamanı; boş bıraktığımız kelime de "hudutları" çıktı. Bu, okumanın tamamını değil o cümleyi doğrular. Ayrıntılar: [PRIOR_ART.md](PRIOR_ART.md).

## Klasörler

| Klasör | İçerik |
|---|---|
| `scans` | Belgenin taramaları |
| `transcription` | Rakam grupları: `t` elle okunan, `o` OCR ile düzeltilen |
| `solution` | Anahtar, düzeltilmemiş ham çözüm, okuma ve çeviriler |
| `code` | Çözücü ve kontrol betikleri |
| `data` | Çözücünün girdileri ve sonuçları, dil modeli |
| `checks` | Kelime sayımı, sınama ve ikinci okuma |

`code` içindeki betikler çalışma sırasında yazıldıkları gibi duruyor; `checks` içindekiler bu klasör düzeninde çalışır. Önceki çalışma taraması: [PRIOR_ART.md](PRIOR_ART.md).

## Emek ve yapay zekâ

- **Oğulcan Gül** ([ogulcangul07](https://github.com/ogulcangul07)): belgenin seçimi, çalışmanın yönetimi, okumanın sorgulanması.
- **Anthropic Claude (Opus 5.5 ve 5.6):** transkripsiyon, anahtarın bulunması, okuma, çeviri ve kaynak taraması.
- **Google Gemini 4 (Carbon ve Neon):** şüpheli kelimelerin ikinci okunuşu ve metnin denetimi.

`checks/calib` içindeki test metinleri cyphersolver projesindeki aziz1922 (João Costa, CC BY 4.0) ve alifuad1921 (Craig Vander Galien) okumalarından alındı.

## Lisans

Okuma, Latin harfli metin, çeviriler, anahtar tabloları, transkripsiyon ve notlar © 2026 Oğulcan Gül, [CC BY 4.0](LICENSE) ile lisanslıdır. Kapsam dışı: taramalar (ABD Ulusal Arşivi kayıtları), `checks/calib` içindeki başkalarına ait metinler, `data/lm_boun.bin` dil modeli (CC BY-SA 4.0) ve betikler.
