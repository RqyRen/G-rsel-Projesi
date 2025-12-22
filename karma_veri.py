import pandas as pd
from deep_translator import GoogleTranslator
import json

# Dosya adı
DOSYA_ADI = 'megaGymDataset.csv'

print(f"📂 '{DOSYA_ADI}' okunuyor...")

try:
    df = pd.read_csv(DOSYA_ADI)
except FileNotFoundError:
    print("❌ Dosya bulunamadı!")
    exit()

# --- NOKTA ATIŞI SEÇİM ---
# Senin uygulamanın kullandığı kelimeler bunlar. 
# Her birinden 25 tane rastgele alacağız ki uygulaman boş kalmasın.
hedefler = ['Lower Back', 'Neck', 'Quadriceps', 'Shoulders']

toplanan_veriler = []

print("🎲 Veriler karıştırılıyor ve seçiliyor...")

for bolge in hedefler:
    # O bölgeye ait satırları bul
    bolge_df = df[df['BodyPart'] == bolge]
    
    # Eğer o bölgeden 25'ten fazla hareket varsa rastgele 25 tane seç
    # Yoksa elinde ne varsa hepsini al
    if len(bolge_df) >= 25:
        ornek = bolge_df.sample(25)
    else:
        ornek = bolge_df
        
    toplanan_veriler.append(ornek)
    print(f"   -> {bolge}: {len(ornek)} adet alındı.")

# Seçilen parçaları birleştirip tek liste yap
yeni_df = pd.concat(toplanan_veriler)

# Listeyi bir kez daha karıştır (Shuffle) ki hepsi alt alta gelmesin
yeni_df = yeni_df.sample(frac=1).reset_index(drop=True)

print(f"✅ Toplam {len(yeni_df)} satır veri hazırlandı.")

# --- ÇEVİRİ KISMI ---
translator = GoogleTranslator(source='auto', target='tr')

def cevir(text):
    if pd.isna(text) or str(text).strip() == "":
        return "Açıklama yok."
    try:
        return translator.translate(str(text)[:300]) 
    except:
        return str(text)

print("🚀 Çeviri Başlıyor (Sadece Açıklamalar)...")

if 'Desc' in yeni_df.columns:
    yeni_df['Desc'] = yeni_df['Desc'].apply(cevir)

# --- KAYDETME (DÜZGÜN FORMATTA) ---
print("💾 '../json/egzersizler.json' oluşturuluyor...")

veri_listesi = yeni_df.to_dict(orient='records')

with open('../json/egzersizler.json', 'w', encoding='utf-8') as f:
    json.dump(veri_listesi, f, ensure_ascii=False, indent=4)

print("🎉 İŞLEM TAMAM! Şimdi 'npm start' yaparsan her bölgeden veri gelecek.")