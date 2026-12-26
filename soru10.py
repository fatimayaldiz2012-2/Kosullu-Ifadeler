
# PROGRAMLAMA TEMELLERİ - 9. SINIF
# SORU 10 - OTOPARK BARİYER SİSTEMİ
# A ŞIKKI - DÜZENLENMİŞ PYTHON PROGRAMI
plaka_kayitli = input("Plaka kayıtlı mı? (E/H): ").upper()
saat = int(input("Saat (0-23): "))
bos_yer = int(input("Boş yer sayısı: "))
if plaka_kayitli != "E":
    print("Giriş izniniz yok.")
elif saat < 7 or saat >= 19:
    print("Otopark kapalı.")
elif bos_yer <= 0:
    print("Otopark dolu.")
else:
    print("Bariyer açıldı.")
# B ŞIKKI - TEST TABLOSU
#
# 1. TEST
# Plaka kayıtlı: H
# Saat: 12
# Boş yer: 5
# Beklenen çıktı: Giriş izniniz yok.
#
# 2. TEST
# Plaka kayıtlı: E
# Saat: 7
# Boş yer: 0
# Beklenen çıktı: Otopark dolu.
#
# 3. TEST
# Plaka kayıtlı: E
# Saat: 19
# Boş yer: 3
# Beklenen çıktı: Otopark kapalı.
#
# 4. TEST
# Plaka kayıtlı: E
# Saat: 7
# Boş yer: 2
# Beklenen çıktı: Bariyer açıldı.
# C ŞIKKI - KAYITLI OLMAYAN ARAÇLARA İZİN VERİLMESİ
# Saat 17 ile 19 arasında kayıtlı olmayan araçlar da
# otoparkta boş yer varsa giriş yapabilir.
plaka_kayitli = input("Plaka kayıtlı mı? (E/H): ").upper()
saat = int(input("Saat (0-23): "))
bos_yer = int(input("Boş yer sayısı: "))
if saat < 7 or saat >= 19:
    if plaka_kayitli == "E":
        print("Otopark kapalı.")
    else:
        print("Giriş izniniz yok.")
elif plaka_kayitli == "E" or (plaka_kayitli == "H" and saat >= 17):
    if bos_yer > 0:
        print("Bariyer açıldı.")
    else:
        print("Otopark dolu.")
else:
    print("Giriş izniniz yok.")
# C ŞIKKI - AÇIKLAMA
#
# Kayıtlı olmayan araçların da saat 17'den itibaren
# giriş yapabilmesi için yeni bir koşul eklenmiştir.
#
# Bu koşula göre plaka kayıtlı olmasa bile saat 17 veya
# daha büyükse ve saat 19'dan küçükse araç giriş yapabilir.
#
# Ayrıca otoparkta boş yer bulunması gerekmektedir.
# Böylece otoparkın çalışma saatleri ve kapasite sınırı
# korunarak yeni kural uygulanmıştır.
