# İYYÜ Tıp Dönem 3 Çıkmışlar

Kurula, yıla ve derse göre çıkmış soru çözme sitesi. Öğrenci çalışmasıdır, üniversitenin resmî sitesi değildir.

Statik sitedir, derleme gerekmez. GitHub Pages `main` dalının kökünden yayınlar.

## Soru ekleme

1. `js/data/archive/questions-kurul-N.js` dosyasını oluştur: `window.QUESTION_DATA.push(...[ ... ]);`
2. `index.html` içinde `js/data/questions.js` satırından sonra bu dosyayı yükle.
3. Görselleri `assets/figures/`, kaynak sayfaları `assets/pages/` altına koy.

Kayıt kimliği `iyyu-d3-kN-YYYY-YYYY-qNNN` biçimindedir. Zorunlu alanlar: `id`, `period` (3), `committee` (1-6), `year`, `number`, `subject`, `stem`, `options` (`label`, `text`, `imageOnly`, `image`), `sourceKeys`, `status`, `correctionNotes`, `needsVisual`, `pages`, `sourceImages`, `visuals`, `visualCaptions`.

`committee` her kayıtta yazılmalıdır; eksikse 1. Kurul sayılır. Kaynakta cevap anahtarı yoksa `sourceKeys` boş dizi kalır, cevap tahmin edilmez. İptal edilen soruda `status` değeri `cancelled` olur.

Yapay zekâ açıklamaları eklenirse `window.ARCHIVE_EXPLANATIONS` ve `window.ARCHIVE_GLOSSARY` kullanılır.

## AI desteği

Şu an yalnız 2025-2026 sorularında var. Metinler `tools/ai/*.txt` içindedir. `py -3 -X utf8 tools/ai/build.py` veri dosyasını üretir, `node tools/check.cjs` denetler. Açıklamalar yapay zekâ üretimidir, bağımsız akademik doğrulama yapılmadı. Eksik veya tartışmalı sorulara açıklama eklenmez; liste ve gerekçeler `build.py` içindeki `X` sözlüğündedir.
