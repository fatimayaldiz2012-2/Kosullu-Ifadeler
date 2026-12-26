# Soru 12: Kargo Ücreti Hesaplama
agirlik = int(input("Ağırlık (kg): "))
mesafe = int(input("Mesafe (km): "))
hizli = input("Hızlı teslimat? (E/H): ").strip().upper()
ucret = 40
if agirlik > 5:
    ucret = ucret + (agirlik - 5) * 8
    if agirlik > 20:
        ucret = ucret + 50
if mesafe > 500:
    ucret = ucret * 2
elif mesafe > 100:
    ucret = ucret + 30

if hizli == "E" and mesafe <= 500:
    ucret = ucret + 25
print("Kargo ücreti:", ucret, "TL")
