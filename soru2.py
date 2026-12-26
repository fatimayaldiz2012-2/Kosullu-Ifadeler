# PROGRAMLAMA TEMELLERİ - 9. SINIF
# SORU 2: 3B YAZICI SICAKLIK KONTROLÜ
sicaklik = int(input("Nozul sıcaklığı (°C): "))
if sicaklik < 190:
    print("Isıtılıyor, bekleyiniz.")
elif sicaklik <= 220:
    print("Baskı başlatıldı.")
else:
    print("Aşırı ısınma! Yazıcı durduruldu.")
print("Kontrol tamamlandı.")
# A ŞIKKI - AKIŞ ŞEMASI
#
# Başla
#   |
# Sıcaklığı gir
#   |
# Sıcaklık < 190 mı?
#   | Evet              | Hayır
# Isıtılıyor       Sıcaklık <= 220 mi?
#                        | Evet       | Hayır
#                  Baskı başlatıldı  Yazıcı durduruldu
#                        |              |
#                 Kontrol tamamlandı
#                        |
#                       Bitir
# B ŞIKKI - AÇIKLAMA
# "Kontrol tamamlandı." mesajı bütün sıcaklık değerlerinde
# ekrana yazdırılır.
# Çünkü print("Kontrol tamamlandı.") komutu if-elif-else
# koşullu yapısının dışındadır.
# Bu nedenle koşullardan hangisi çalışırsa çalışsın
# son mesaj mutlaka ekrana yazdırılır.
