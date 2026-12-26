
# PROGRAMLAMA TEMELLERİ - 9. SINIF
# SORU 3 - ŞEHİR İÇİ ULAŞIM KARTI
# Kullanıcıdan yaş ve öğrenci kartı bilgisi alınır.
yas = int(input("Yaşınız: "))
ogrenci = input("Öğrenci kartınız var mı? (E/H): ")
# 6 yaşından küçükler ve 65 yaş ve üzerindekiler ücretsizdir.
if yas < 6 or yas >= 65:
    ucret = 0
# Öğrenci kartı olan yolcular 9 TL öder.
elif ogrenci == "E":
    ucret = 9
# Diğer yolcular 20 TL öder.
else:
    ucret = 20
# Biniş ücreti ekrana yazdırılır.
print("Biniş ücreti:", ucret, "TL")
# A ŞIKKI - BOŞLUKLARIN CEVAPLARI
#
# (1) or
# (2) elif
# (3) ==
# (4) else
# B ŞIKKI - AÇIKLAMA
#
# (1) numaralı boşluğa "and" yazılırsa program yanlış
# ücret hesaplayabilir.
#
# Çünkü 6 yaşından küçük veya 65 yaş ve üzerindeki
# yolcuların ücretsiz olması gerekmektedir.
#
# "and" kullanıldığında iki koşulun aynı anda doğru
# olması gerekir. Ancak bir yolcunun yaşı hem 6'dan
# küçük hem de 65 veya daha büyük olamaz.
#
# Bu nedenle ücretsiz olması gereken yolculara yanlış
# ücret uygulanabilir.
