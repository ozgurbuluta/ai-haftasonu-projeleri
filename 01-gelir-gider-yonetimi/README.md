# Gelir-Gider Yönetimi

Beş örnek harcama metnini kategorilere ayırıp toplamları gösteren Python uygulaması.

---

## Ne Yapıyor?

`python main.py --demo` ile örneklerin tarih, mağaza ve tutar bilgilerini görüp kategori toplamlarını kontrol edebilirsin. Etiketler önceden belirlendi. Bu komut Python 3.10 ve üzeriyle internetsiz çalışır. Örneklerin toplamı 613,49 TL.

`python main.py` ise aynı metinleri Claude'a gönderir. Bu seçenek için [kurulumu](../KURULUM.md) tamamla. API kullanımı ücretli olabilir. Bu sürüm yalnızca metin alır. Fiş görseli yüklemek istersen aşağıdaki görsel okuma rehberine bak.

---

## Öğrenilecekler

| Beceri | Bu Projede |
|--------|------------|
| [Görsel Okuma](../skills/gorsel-okuma.md) | Fiş fotoğrafından bilgi çıkarma |
| [Yapılandırılmış Çıktı](../skills/yapilandirilmis-cikti.md) | JSON formatında cevap alma |
| [Araç Kullanımı](../skills/arac-kullanimi.md) | Claude'a araç tanımlama |

---

## Çalıştırma

```bash
# Proje klasörüne git
cd 01-gelir-gider-yonetimi

# Önce örnek verilerle dene
python main.py --demo
```

---

## Kod Açıklaması

### Structured Output

Claude'dan düz metin yerine JSON formatında cevap almak için `response_format` kullanıyoruz:

```python
response = client.messages.create(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    messages=[...],
    # Claude'a JSON döndürmesini söylüyoruz
    response_format={"type": "json"}
)
```

### Kategori Sistemi

Prompt'ta kategorileri açıkça tanımlıyoruz:

```
Kategoriler: market, restoran, ulasim, eglence, fatura, saglik, diger
```

Claude bu kategorilerden birini seçmek zorunda kalıyor.

---

## Örnek Çıktı

```json
{
  "tutar": 156.50,
  "para_birimi": "TRY",
  "tarih": "2024-01-15",
  "magaza": "Migros",
  "kategori": "market",
  "aciklama": "Haftalık market alışverişi"
}
```

---

## Denemeler

Projeyi geliştirmek için şunları deneyebilirsin:

1. **Görsel okuma ekle:** `main.py`'deki metin yerine gerçek fiş fotoğrafı yükle
2. **Çoklu harcama:** Bir banka ekstresinden tüm harcamaları çıkar
3. **Özet rapor:** Ay sonunda kategori bazlı toplam harcama hesapla
4. **Bütçe uyarısı:** Bir kategoride limit aşılınca uyar

---

## Kaynaklar

- [Claude Vision API](https://docs.anthropic.com/en/docs/build-with-claude/vision)
- [Structured Output](https://docs.anthropic.com/en/docs/build-with-claude/structured-output)
