
# PROGRAMLAMA TEMELLERİ - 9. SINIF
# SORU 9 - BURS BAŞVURULARI
# C ŞIKKI - DÜZELTİLMİŞ PYTHON PROGRAMI
ort = float(input("Ortalama: "))
ceza = input("Disiplin cezası var mı? (E/H): ").upper()
dev = int(input("Özürsüz devamsızlık (gün): "))
# Disiplin cezası olan veya devamsızlığı 10 günü
# aşan öğrencilere burs verilmez.
if ceza == "E" or dev > 10:
    print("Burs verilemez.")
# Ortalama 85 ve üzerindeyse tam burs verilir.
elif ort >= 85:
    print("Tam burs")
# Ortalama 70 ve 85'in altındaysa yarım burs verilir.
elif ort >= 70:
    print("Yarım burs")
# Ortalama 70'in altındaysa burs verilmez.
else:
    print("Burs verilemez.")
# A ŞIKKI - İKİ FARKLI MANTIK HATASI
# 1. HATA: AND OPERATÖRÜNÜN KULLANILMASI
#
# Örnek giriş:
# Ortalama: 90
# Disiplin cezası: E
# Devamsızlık: 5
#
# Hatalı programın çıktısı: Yarım burs
# Olması gereken çıktı: Burs verilemez.
#
# Açıklama:
# Disiplin cezası bulunan öğrenciye devamsızlığı
# ne olursa olsun burs verilmemelidir.
# AND yerine OR kullanılmalıdır.
# 2. HATA: KOŞULLARIN YANLIŞ SIRALANMASI
#
# Örnek giriş:
# Ortalama: 90
# Disiplin cezası: H
# Devamsızlık: 0
#
# Hatalı programın çıktısı: Yarım burs
# Olması gereken çıktı: Tam burs
#
# Açıklama:
# Ortalamanın 85 veya üzerinde olması durumunda
# tam burs verilmelidir.
# Ancak ort >= 70 koşulu önce yazıldığı için
# tam burs koşuluna ulaşılamamaktadır.
# B ŞIKKI - TAM BURS MESAJININ YAZDIRILMAMA NEDENİ
#
# Hatalı programda önce ort >= 70 koşulu kontrol edilir.
# Ortalama 85 veya üzerinde olduğunda bu koşul da
# doğru olduğu için "Yarım burs" mesajı yazdırılır.
#
# Bu nedenle ort >= 85 koşuluna hiçbir zaman
# ulaşılamaz ve "Tam burs" mesajı yazdırılamaz.
#
# Çözüm:
# Önce ort >= 85, ardından ort >= 70 koşulu
# kontrol edilmelidir.
