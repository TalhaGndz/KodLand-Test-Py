# Evden Kaç

![Oyun Arayüzü](screenshots/main.png)

## Oyun Hakkında

Evden Kaç, Pygame Zero kullanılarak geliştirilen yukarıdan bakış açısına sahip (Roguelike) bir kaçış oyunudur.

Oyuncu, gizemli bir evde uyanır ve içeride kilitli kaldığını fark eder. Çıkış kapısı yalnızca gizli anahtar ile açılmaktadır. Evin içerisinde devriye gezen askerler bulunmaktadır. Neyse ki askerlerin tamamı ileri derecede miyoptur. Uzakta kaldığınız sürece sizi fark edemezler, ancak çok yaklaşırsanız yakalanırsınız.

Göreviniz dolapları araştırarak anahtarı bulmak ve çıkış kapısını açarak evden kaçmaktır.

---

## Oyun Özellikleri

- Roguelike türünde yukarıdan bakış oynanış
- Hikaye başlangıç ekranı
- Tıklanabilir ana menü
- Müzik açma/kapatma seçeneği
- Arka plan müziği
- Ses efektleri
- Sprite animasyonlu oyuncu
- Sprite animasyonlu düşmanlar
- Devriye gezen iki asker
- Engel ve çarpışma sistemi
- Anahtar bulma mekaniği
- Kazanma ve kaybetme ekranları
- Oyunu tekrar başlatabilme

---

## Kontroller

| Tuş | Görev |
|------|--------|
| W A S D / Yön Tuşları | Hareket |
| E | Dolabı araştır / Kapıyı aç |
| SPACE | Hikaye ekranını geç |
| R | Yeniden başlat / Ana menüye dön |

---

## Oyun Kuralları

- Dolabı araştırarak gizli anahtarı bulun.
- Askerlere fazla yaklaşmayın.
- Anahtarı aldıktan sonra çıkış kapısını açın.
- Yakalanmadan evden kaçmayı başarın.

---

## Kullanılan Teknolojiler

- Python 3
- Pygame Zero
- math
- random

---

## Projeyi Çalıştırma

1. Gerekli kütüphaneleri kurun.

```bash
pip install pgzero pygame
```

2. Proje klasörüne girin.

3. Oyunu çalıştırın.

```bash
pgzrun main.py
```

---

## Not

Bu proje, Python LVL1 Eğitmen Adayları değerlendirme görevi kapsamında geliştirilmiştir.