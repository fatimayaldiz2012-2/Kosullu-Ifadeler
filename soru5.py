
# PROGRAMLAMA TEMELLERİ - 9. SINIF
# SORU 5 - SERA İKLİMLENDİRME
# A ŞIKKI - HATALARIN DÜZELTİLMİŞ HALİ
sicaklik = int(input("Sera sıcaklığı: "))
if sicaklik < 18:
    print("Isıtıcı açıldı.")
elif sicaklik <= 28:
    print("Sıcaklık ideal.")
else:
    print("Havalandırma açıldı.")
# A ŞIKKI - HATALAR VE DÜZELTMELERİ
#
# 1. satır: input() ile alınan değer int() kullanılarak
# tam sayıya dönüştürülmelidir.
#
# 2. satır: if sicaklik < 18: şeklinde yazılmalıdır.
# Karşılaştırma koşulunun sonunda iki nokta bulunmalıdır.
#
# 4. satır: elif sicaklik <= 28: şeklinde yazılmalıdır.
# elif koşulunun sonunda iki nokta bulunmalıdır.
#
# 6. satır: else: şeklinde yazılmalıdır.
# else ifadesinden sonra iki nokta bulunmalıdır.
#
# 3, 5 ve 7. satırlardaki print komutları
# kendilerinden önceki koşullara göre girintili olmalıdır.
# B ŞIKKI - 28 DEĞERİ İÇİN ÇIKTI
#
# Kullanıcı 28 değerini girdiğinde:
#
# Sera sıcaklığı: 28
# Sıcaklık ideal.
#
# Açıklama:
# 28 değeri 18'den küçük değildir.
# Ancak 28'e eşit olduğu için sicaklik <= 28
# koşulu doğrudur ve "Sıcaklık ideal." mesajı yazdırılır.
