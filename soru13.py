# Soru 13b: Akıllı Sulama Sistemi
nem = float(input("Toprak nemi (%): "))
sicaklik = float(input("Hava sıcaklığı (°C): "))
yagmur = input("Yağmur beklentisi (E/H): ").strip().upper()
saat = int(input("Saat (0-23): "))
# K5: Acil durum (nem < 10 ise K2 ve K3 uygulanmaz, saat ve yağmura bakılmaz)
if nem < 10:
    sure = 20 if sicaklik >= 30 else 10
    print(f"Sulama başladı: {sure} dakika")
# K1: Nem %30 veya üzerindeyse sulama yapılmaz
elif nem >= 30:
    print("Sulama gerekmiyor.")
# K2: Nem %30'un altında ve yağmur bekleniyorsa sulama yapılmaz
elif yagmur == "E":
    print("Yağmur bekleniyor, sulama iptal.")
# K3: Nem %30'un altında, yağmur beklenmiyor ve saat 11..15 (11 dahil, 16 hariç) ise ertelenir
elif 11 <= saat < 16:
    print("Sulama ertelendi.")
# K4: Diğer durumlarda sulama yapılır
else:
    sure = 20 if sicaklik >= 30 else 10
    print(f"Sulama başladı: {sure} dakika")
