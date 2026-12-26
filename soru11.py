# Soru 11a: Ay numarasına (1-12) ve yıla göre ayın gün sayısını bulma
ay = int(input("Ay numarasını giriniz (1-12): "))
yil = int(input("Yılı giriniz: "))
if ay < 1 or ay > 12:
    print("Geçersiz ay")
elif ay in (4, 6, 9, 11):
    print(30)
elif ay == 2:
    # Artık yıl kuralı: 4'e bölünüp 100'e bölünmeyenler veya 400'e bölünenler
    artik_yil = (yil % 4 == 0 and yil % 100 != 0) or (yil % 400 == 0)
    if artik_yil:
        print(29)
    else:
        print(28)
else:
    print(31)
