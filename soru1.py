# SORU 1 - Kütüphane İade Takibi
# Kullanıcıdan kitabın kaç gündür kendisinde olduğunu alırız.
gun = int(input("Kitap kaç gündür sizde? "))
# Kitap 15 gün veya daha az süredir kullanıcıdaysa
if gun <= 15:
    print("Teşekkürler, zamanında iade ettiniz.")
# Kitap 16-30 gün arasındaysa
elif gun <= 30:
    bekleme = (gun - 15) * 2
    print(bekleme, "gün boyunca yeni kitap alamazsınız.")
# Kitap 30 günden fazla süredir kullanıcıdaysa
else:
    print("Kütüphane sorumlusu ile görüşünüz.")
# A ŞIKKI - ÖRNEK ÇIKTILAR
# 15 gün girilirse:
# Teşekkürler, zamanında iade ettiniz.
# 16 gün girilirse:
# 2 gün boyunca yeni kitap alamazsınız.
# 30 gün girilirse:
# 30 gün boyunca yeni kitap alamazsınız.
# 31 gün girilirse:
# Kütüphane sorumlusu ile görüşünüz.
# B ŞIKKI - AÇIKLAMA
# 10 sayısı 15'ten küçük olduğu için ilk if koşulu doğrudur.
# Bu nedenle zamanında iade mesajı ekrana yazdırılır.
# elif ve else bölümleri çalıştırılmaz.
