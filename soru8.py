
# PROGRAMLAMA TEMELLERİ - 9. SINIF
# SORU 8 - ELEKTRİK FATURASI
# A ŞIKKI - ELEKTRİK FATURASI HESAPLAMA PROGRAMI
abone_turu = input("Abone türü (M/T): ").strip().upper()
tuketim = float(input("Aylık elektrik tüketimi (kWh): "))
if (abone_turu != "M" and abone_turu != "T") or tuketim < 0:
    print("Hatalı giriş")
else:
    if abone_turu == "M":
        if tuketim <= 240:
            fatura = tuketim * 2
        else:
            fatura = (240 * 2) + ((tuketim - 240) * 3)
    else:
        fatura = tuketim * 4
    print("Fatura tutarı:", f"{fatura:.2f}", "TL")
    if fatura > 1000:
        print("Tasarruf önerilerimizi inceleyiniz.")
# B ŞIKKI - 300 kWh TÜKETEN MESKEN ABONESİ
# İlk 240 kWh için:
# 240 * 2 = 480 TL
# Kalan tüketim:
# 300 - 240 = 60 kWh
# Kalan 60 kWh için:
# 60 * 3 = 180 TL
# Toplam fatura:
# 480 + 180 = 660 TL
# Sonuç: 660 TL
# C ŞIKKI - MANTIK HATASININ AÇIKLANMASI
# Programın 300 kWh tüketim için 900 TL hesaplamasının
# nedeni, bütün tüketimin 3 TL üzerinden hesaplanması olabilir.
#
# Ancak mesken abonelerinde ilk 240 kWh için 2 TL,
# 240 kWh üzerindeki tüketim için 3 TL uygulanmalıdır.
#
# Doğru hesaplama:
# (240 * 2) + (60 * 3) = 660 TL
#
# Bu nedenle 900 TL sonucu yanlıştır.
# Doğru fatura tutarı 660 TL olmalıdır.
