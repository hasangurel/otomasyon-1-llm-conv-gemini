# 🎭 Gemini Tartışma Simülasyonu

Gemini AI kullanarak otomatik tartışma simülasyonu yapan Python uygulaması. Program, verdiğiniz bir soru üzerine **Tez** ve **Antitez** rolleriyle 3 tur tartışma yapar ve sonunda bir **Hakem** nihai kararı verir.

## ✨ Özellikler

- 🤖 **3 Farklı AI Rolü**: Tez (EVET), Antitez (HAYIR), Hakem
- 🔥 **3 Turlu Tartışma**: Her tur birbirinin argümanlarına yanıt verir
- ⚖️ **Tarafsız Hakem Kararı**: Tüm argümanları değerlendirip net karar verir
- 🎨 **Renkli Terminal Çıktısı**: Colorama ile görsel zenginlik
- 🛡️ **Hata Yönetimi**: API hatalarını yakalar ve gösterir

## 📋 Gereksinimler

- Python 3.7 veya üzeri
- Gemini API anahtarı ([buradan alabilirsiniz](https://aistudio.google.com/app/apikey))

## 🚀 Kurulum

### ⚡ Hızlı Kurulum (Önerilen)

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

Setup scripti otomatik olarak:
- ✅ Python kontrolü yapar
- ✅ `.env` dosyasını oluşturur
- ✅ Gerekli paketleri yükler

---

### 📝 Manuel Kurulum

### 1. Projeyi Klonlayın

```bash
git clone <repo-url>
cd llm-muhabbet
```

### 2. Gerekli Paketleri Yükleyin

```bash
pip install -r requirements.txt
```

**requirements.txt içeriği:**
```
google-generativeai
python-dotenv
colorama
```

### 3. API Anahtarını Ayarlayın

`.env` dosyası oluşturun ve Gemini API anahtarınızı ekleyin:

```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

Sonra `.env` dosyasını açıp API anahtarınızı girin:

```env
# Gemini API Key
# Get your API key from: https://aistudio.google.com/app/apikey
GEMINI_API_KEY=your_api_key_here
```

> **Not:** API anahtarınızı [Google AI Studio](https://aistudio.google.com/app/apikey) adresinden ücretsiz alabilirsiniz.

## 🎮 Kullanım

### Programı Çalıştırın

```bash
python tartisma.py
```

### Soru Sorun

Program size bir soru soracak:

```
Tartışma sorunuzu girin: Yapay zeka tehlikeli mi?
```

### Sonucu İzleyin

Program otomatik olarak:
1. ✅ **TUR 1**: Tez ve Antitez ilk argümanlarını sunar
2. ✅ **TUR 2**: Birbirlerinin argümanlarına yanıt verir
3. ✅ **TUR 3**: Son argümanlarını güçlendirir
4. ✅ **HAKEM**: Tüm tartışmayı değerlendirip nihai kararı verir

**Toplam Süre:** Yaklaşık 2-3 dakika

## 💡 Örnek Sorular

- "Yapay zeka insanlığın geleceği için bir tehdit mi?"
- "Sosyal medya zararlı mı?"
- "Kitap okumak gerekli mi?"
- "Spor yapmak zorunlu mu?"
- "Kahve sağlıklı mı?"
- "Uzaktan çalışma daha verimli mi?"

## 📂 Proje Yapısı

```
llm-muhabbet/
├── tartisma.py          # Ana program
├── test_api.py          # API test scripti
├── requirements.txt     # Python bağımlılıkları
├── .env.example         # Örnek environment dosyası
├── .env                 # API anahtarınız (git'e eklenmez)
└── README.md            # Bu dosya
```

## 🔧 Sorun Giderme

### "GEMINI_API_KEY bulunamadı" Hatası

`.env` dosyasını oluşturup API anahtarınızı eklediğinizden emin olun.

### "Model not found" Hatası

Program otomatik olarak `models/gemini-2.5-flash` modelini kullanır. Mevcut modelleri görmek için:

```bash
python test_api.py
```

### Encoding Hatası (Windows)

Program otomatik olarak Windows için UTF-8 encoding kullanır. Sorun devam ederse:

```bash
chcp 65001
python tartisma.py
```

### Program Donuyor

API çağrıları 10-20 saniye sürebilir. Lütfen sabırla bekleyin. Her adımda "[API çağrısı yapılıyor...]" mesajını göreceksiniz.

## 🎨 Çıktı Renkleri

- 🟣 **Magenta**: Sistem mesajları ve başlıklar
- 🟢 **Yeşil**: Tez argümanları
- 🔴 **Kırmızı**: Antitez argümanları
- 🔵 **Mavi**: Hakem kararı
- 🟡 **Sarı**: Bilgi mesajları
- 🔴 **Kırmızı**: Hata mesajları

## 📝 Lisans

Bu proje açık kaynaklıdır ve herkes tarafından kullanılabilir.

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Commit yapın (`git commit -m 'Add some amazing feature'`)
4. Push yapın (`git push origin feature/amazing-feature`)
5. Pull Request açın

## 📧 İletişim

Sorularınız için issue açabilirsiniz.

---

**Made with ❤️ using Google Gemini AI**
