# Nişan Fotoğraf Paylaşım Uygulaması

Bu uygulama, nişan davetlilerinin çektikleri fotoğraf ve videoları paylaşabilmeleri için geliştirilmiştir.

## Özellikler

- 📸 Fotoğraf ve video yükleme
- 🎨 Modern ve responsive tasarım
- 🔒 Güvenli dosya yükleme (dosya türü ve boyut kontrolü)
- 📱 Mobil uyumlu arayüz
- 🎉 Teşekkür ekranı

## Kurulum

1. Gerekli kütüphaneleri yükleyin:
```bash
pip install -r requirements.txt
```

2. Uygulamayı çalıştırın:
```bash
python app.py
```

3. Tarayıcınızda `http://localhost:5000` adresine gidin.

## Dosya Limitleri

- Maksimum dosya boyutu: 50MB
- İzin verilen dosya türleri: PNG, JPG, JPEG, GIF, MP4, MOV, AVI

## Deployment

Bu uygulama Render.com'da deploy edilmek üzere hazırlanmıştır:

1. GitHub'a yükleyin
2. Render.com'da yeni Web Service oluşturun
3. GitHub repo'nuzu bağlayın
4. Deploy edin

## QR Kod Oluşturma

Deploy edilen URL'yi [QRCode Monkey](https://www.qrcode-monkey.com/) ile QR koda çevirin ve kartlara bastırın. 