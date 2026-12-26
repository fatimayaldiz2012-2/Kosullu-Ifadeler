
# PROGRAMLAMA TEMELLERİ - 9. SINIF
# SORU 6 - TEKNOLOJİ FUARI GEZİSİ
# A ŞIKKI - KATILABİLME DURUMLARI
# Elif
veli_izni = "E"
ortalama = 65
kulup_uyesi = "E"
katilabilir = veli_izni == "E" and (ortalama >= 70 or kulup_uyesi == "E")
print("Elif katılabilir:", katilabilir)
# Mert
veli_izni = "H"
ortalama = 90
kulup_uyesi = "E"
katilabilir = veli_izni == "E" and (ortalama >= 70 or kulup_uyesi == "E")
print("Mert katılabilir:", katilabilir)
# Zeynep
veli_izni = "E"
ortalama = 70
kulup_uyesi = "H"
katilabilir = veli_izni == "E" and (ortalama >= 70 or kulup_uyesi == "E")
print("Zeynep katılabilir:", katilabilir)
# Can
veli_izni = "E"
ortalama = 69
kulup_uyesi = "H"
katilabilir = veli_izni == "E" and (ortalama >= 70 or kulup_uyesi == "E")
print("Can katılabilir:", katilabilir)
# B ŞIKKI - PARANTEZLERİN KALDIRILMASI
# Parantezler kaldırıldığında and işlemi,
# or işleminden önce gerçekleştirilir.
#
# Bu durumda ifade şu şekilde değerlendirilir:
# (veli_izni == "E" and ortalama >= 70)
# or kulup_uyesi == "E"
#
# Mert'in veli izni olmadığı için normalde
# fuara katılması mümkün değildir.
#
# Ancak kulüp üyesi olduğu için parantezsiz
# ifadede sonuç True olur.
#
# Bu nedenle sonucu değişen öğrenci Mert'tir.
# A ŞIKKI - SONUÇLAR
#
# Elif: True
# Mert: False
# Zeynep: True
# Can: False
#
# B ŞIKKI - SONUÇ
#
# Sonucu değişen öğrenci: Mert
# Parantezler kaldırıldığında sonuç False yerine True olur.
