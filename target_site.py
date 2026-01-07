from flask import Flask, request, render_template_string, redirect, url_for
import subprocess
import sys
import time

app = Flask(__name__)


AKTIF_SIFRE = "admin"


HTML_SETUP = """
<!DOCTYPE html>
<html>
<head>
    <title>Meydan Okuma Ayarı</title>
    <style>
        body { background-color: #0d0d0d; color: #00ff41; font-family: 'Courier New', Courier, monospace; text-align: center; padding-top: 50px; }
        
        
        .container { border: 1px solid #00ff41; padding: 20px; display: inline-block; box-shadow: 0 0 20px #00ff41; }
        input { padding: 10px; width: 300px; font-size: 16px; background: black; color: white; border: 1px solid #00ff41; }
        button { margin-top: 15px; padding: 10px 25px; font-size: 18px; background-color: #00ff41; color: black; border: none; cursor: pointer; font-weight: bold; }
        button:hover { background-color: white; }

        
        #hack-overlay {
            display: none; 
            position: fixed;
            top: 0; left: 0; width: 100%; height: 100%;
            background-color: black;
            z-index: 9999;
            color: #00ff41;
            flex-direction: column;
            justify-content: center;
            align-items: center;
        }
        .blinking { animation: blinker 1s linear infinite; }
        @keyframes blinker { 50% { opacity: 0; } }
    </style>
    
    <script>
        function baslatHack() {
        
            var sifre = document.getElementById("sifreInput").value;
            if (sifre.trim() == "") return; 
            document.getElementById("hack-overlay").style.display = "flex";
            
          
            setTimeout(function() { document.getElementById("status").innerHTML = "Wordlist Yükleniyor..."; }, 1000);
            setTimeout(function() { document.getElementById("status").innerHTML = "Portlar Taranıyor..."; }, 2500);
            setTimeout(function() { document.getElementById("status").innerHTML = "Brute-Force Başlatıldı!"; }, 4000);
        }
    </script>
</head>
<body>

    <div id="hack-overlay">
        <h1 style="font-size: 50px;"> SİSTEM HACKLENİYOR </h1>
        <h2 id="status" class="blinking">Bağlantı Kuruluyor...</h2>
        <p>Lütfen bekleyin, şifreniz kırılıyor...</p>
        <img src="https://media.giphy.com/media/L1R1TVTh2RhtR5Jgww/giphy.gif" width="100">
    </div>

    <div class="container">
        <h1>Hacker'a Meydan Oku! </h1>
        <p>Sistemi kırmamız için bir şifre belirle:</p>
        
        <form method="POST" action="/ayarla" onsubmit="baslatHack()">
            <input type="text" id="sifreInput" name="yeni_sifre" placeholder="Zor bir şifre yaz..." required autocomplete="off">
            <br>
            <button type="submit">BAŞLAT VE İZLE</button>
        </form>
        <p style="font-size:12px; margin-top:20px;">*Arka planda saldırı otomatik başlayacaktır.</p>
    </div>

</body>
</html>
"""

HTML_LOGIN = """
<!DOCTYPE html>
<html>
<head>
    <title>Giriş Paneli</title>
    <style>
        body { background-color: #2c3e50; color: white; font-family: sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; }
        .box { background-color: #ecf0f1; color: #333; padding: 40px; border-radius: 10px; box-shadow: 0 0 15px black; text-align: center; }
        input { display: block; margin: 10px auto; padding: 10px; width: 80%; }
        button { background-color: #e74c3c; color: white; border: none; padding: 10px; width: 90%; cursor: pointer; }
        button:hover { background-color: #c0392b; }
        .alert { color: red; font-weight: bold; animation: blinker 1s linear infinite; }
        @keyframes blinker { 50% { opacity: 0; } }
    </style>
</head>
<body>
    <div class="box">
        <h2> Kilitli Sistem</h2>
        <p class="alert"> SALDIRI TESPİT EDİLDİ! </p>
        <p>Şu an birisi şifreyi deniyor...</p>
        <form method="POST">
            <input type="text" name="username" value="admin" readonly>
            <input type="password" name="password" placeholder="Şifre">
            <button type="submit">Giriş Yap</button>
        </form>
        <p style="color:red">{{ msg }}</p>
    </div>
</body>
</html>
"""

@app.route("/")
def ana_sayfa():
    return render_template_string(HTML_SETUP)

@app.route("/ayarla", methods=["POST"])
def sifre_ayarla():
    global AKTIF_SIFRE
    girilen = request.form.get("yeni_sifre")
    
    if girilen:
        AKTIF_SIFRE = girilen
        print(f"\n[SİSTEM] Yeni hedef şifre belirlendi: {AKTIF_SIFRE}")
        
    
        time.sleep(3)
        
        print("[SİSTEM] Saldırı botu otomatik olarak başlatılıyor... 🚀\n")
        subprocess.Popen([sys.executable, "attacker.py"])

        return redirect(url_for('login_ekrani'))
    return "Şifre boş olamaz!"

@app.route("/login", methods=["GET", "POST"])
def login_ekrani():
    msg = ""
    if request.method == "POST":
        denenen_sifre = request.form.get("password")
        if denenen_sifre == AKTIF_SIFRE:
            return "<h1>TEBRİKLER! ŞİFREYİ BULDUNUZ! </h1>", 200
        else:
            msg = "Hatalı Şifre!"
            return render_template_string(HTML_LOGIN, msg=msg), 401
    return render_template_string(HTML_LOGIN, msg=msg)

if __name__ == "__main__":
    app.run(port=5000)