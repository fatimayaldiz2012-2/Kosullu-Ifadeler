
# PROGRAMLAMA TEMELLERİ - 9. SINIF
# SORU 4 - DÖNEM SONU BELGELERİ
# A ŞIKKI - PYTHON PROGRAMI
ortalama = float(input("Öğrencinin ortalamasını giriniz: "))
devamsizlik = int(input("Özürsüz devamsızlık gün sayısını giriniz: "))
if devamsizlik > 5:
    print("Belge verilmez.")
elif ortalama >= 85:
    print("Takdir Belgesi")
elif ortalama >= 70:
    print("Teşekkür Belgesi")
else:
    print("Belge verilmez."
# A ŞIKKI - AÇIKLAMA
# Öncelikle öğrencinin özürsüz devamsızlık gün sayısı kontrol edilir.
# Devamsızlık 5 günü geçerse ortalaması ne olursa olsun belge verilmez.
# Devamsızlık 5 veya daha az ise öğrencinin ortalamasına bakılır.
# Ortalama 85 ve üzerindeyse Takdir Belgesi verilir.
# Ortalama 70 ve 85'in altındaysa Teşekkür Belgesi verilir.
# Ortalama 70'in altındaysa belge verilmez.
# B ŞIKKI - ÖRNEK ÇIKTILAR
# 1. ÖĞRENCİ
# Ortalama: 85
# Özürsüz devamsızlık: 6 gün
# Çıktı: Belge verilmez.
# Açıklama: Devamsızlık 5 günü geçtiği için belge alamaz.
# 2. ÖĞRENCİ
# Ortalama: 70
# Özürsüz devamsızlık: 5 gün
# Çıktı: Teşekkür Belgesi
# Açıklama: Devamsızlık sınırı aşılmamıştır ve
# ortalama 70 olduğu için Teşekkür Belgesi alır.
