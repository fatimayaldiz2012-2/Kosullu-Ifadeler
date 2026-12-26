
# PROGRAMLAMA TEMELLERİ - 9. SINIF
# SORU 7 - KIYAFET ÖNERİSİ UYGULAMASI
# A ŞIKKI - PROGRAM A
print("PROGRAM A")
# 32 derece
s = 32
print("32 derece için:")
if s >= 30:
    print("Bol su için.")
if s >= 20:
    print("Tişört yeterli.")
if s >= 10:
    print("Ceket alın.")
else:
    print("Mont giyin.")
# 22 derece
s = 22
print("22 derece için:")
if s >= 30:
    print("Bol su için.")
if s >= 20:
    print("Tişört yeterli.")
if s >= 10:
    print("Ceket alın.")
else:
    print("Mont giyin.")
# 5 derece
s = 5
print("5 derece için:")
if s >= 30:
    print("Bol su için.")
if s >= 20:
    print("Tişört yeterli.")
if s >= 10:
    print("Ceket alın.")
else:
    print("Mont giyin.")
# PROGRAM B
print("\nPROGRAM B")
# 32 derece
s = 32
print("32 derece için:")
if s >= 30:
    print("Bol su için.")
elif s >= 20:
    print("Tişört yeterli.")
elif s >= 10:
    print("Ceket alın.")
else:
    print("Mont giyin.")
# 22 derece
s = 22
print("22 derece için:")
if s >= 30:
    print("Bol su için.")
elif s >= 20:
    print("Tişört yeterli.")
elif s >= 10:
    print("Ceket alın.")
else:
    print("Mont giyin.")
# 5 derece
s = 5
print("5 derece için:")
if s >= 30:
    print("Bol su için.")
elif s >= 20:
    print("Tişört yeterli.")
elif s >= 10:
    print("Ceket alın.")
else:
    print("Mont giyin.")
# A ŞIKKI - SONUÇLAR
#
# PROGRAM A:
# 32 derece: Bol su için, Tişört yeterli, Ceket alın.
# 22 derece: Tişört yeterli, Ceket alın.
# 5 derece: Mont giyin.
#
# PROGRAM B:
# 32 derece: Bol su için.
# 22 derece: Tişört yeterli.
# 5 derece: Mont giyin.
# B ŞIKKI - AÇIKLAMA
#
# Görevini doğru yapan program B'dir.
# Çünkü if-elif-else yapısında yalnızca ilk doğru
# koşulun komutu çalıştırılır.
#
# Program A'da birbirinden bağımsız if ifadeleri
# kullanıldığı için birden fazla koşul doğru olabilir.
# Bu nedenle aynı anda birden fazla öneri gösterilir.
#
# Program B'de elif kullanıldığı için yalnızca
# bir öneri ekrana yazdırılır.
