#  Automated Brute-Force Simulation Tool

Bu proje, modern web uygulamalarındaki **Broken Authentication** zafiyetlerini simüle etmek ve **Offensive Security (Saldırı Güvenliği)** yetkinliklerini geliştirmek amacıyla oluşturulmuş bir siber güvenlik laboratuvarıdır.

##  Proje Hakkında
Sistem, kullanıcıdan bir hedef şifre belirlemesini ister ve ardından Python ile geliştirilmiş bir **Bot**, **RockYou** wordlist'ini kullanarak bu şifreyi kırmak için otomatik saldırı başlatır.

Tamamen eğitim amaçlıdır ve **Red Team** operasyonlarındaki saldırı vektörlerini anlamak için tasarlanmıştır.

##  Teknik Mimari
* **Target System:** Flask (Python) tabanlı zafiyetli login paneli simülasyonu.
* **Exploit Tool:** `requests` kütüphanesi kullanan, HTTP POST tabanlı özel Brute-Force aracı.
* **Network:** Ngrok tünelleme servisi ile yerel ağın (Localhost) dış dünyaya açılması.
* **Automation:** `subprocess` modülü ile tetiklenen arka plan saldırı süreçleri.
* **Interface:** Matrix temalı, JavaScript destekli dinamik durum yönetimi.

## Kurulum ve Çalıştırma

1. Repoyu klonlayın:
   ```bash
   git clone [https://github.com/KULLANICI_ADIN/Brute-Force-Simulation-Lab.git](https://github.com/KULLANICI_ADIN/Brute-Force-Simulation-Lab.git)
Gerekli kütüphaneleri yükleyin  
Bash:  pip install flask requests colorama
Web sunucusunu başlatın:

Bash: python target_site.py
(Opsiyonel) İnternet üzerinden test etmek için Ngrok kullanın:

Bash: .\ngrok http 5000
