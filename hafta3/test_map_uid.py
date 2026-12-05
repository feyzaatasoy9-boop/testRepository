UID_SEHIR = {
    "04A1B2C3": "Ankara",
    "04D4E5F6": "İzmir",
    "0411AA22": "Bursa",
    "04BB33CC": "Konya",
    "0444DD55": "Adana",
}

teslim_edilenler = set()


def temizle_uid(uid):
    return uid.strip().upper()


def uid_to_city(uid):
    return UID_SEHIR.get(temizle_uid(uid))


def teslim_et(uid):
    uid = temizle_uid(uid)
    if uid == "":
        return "HATA_BOS_UID"
    sehir = uid_to_city(uid)
    if sehir is None:
        return "RED_BILINMEYEN_UID"
    if sehir in teslim_edilenler:
        return "RED_SEHIR_DOLU"
    teslim_edilenler.add(sehir)
    return "TESLIM_OK"


def kalan_sehirler():
    kalan = []
    for sehir in UID_SEHIR.values():
        if sehir not in teslim_edilenler:
            kalan.append(sehir)
    return kalan


if __name__ == "__main__":
    koliler = ["04A1B2C3", "04a1b2c3", "FFFFFFFF", " 0411AA22 ", "", "04D4E5F6"]
    for uid in koliler:
        print(repr(uid), "->", uid_to_city(uid), "->", teslim_et(uid))
    print("Teslim edilen şehirler:", teslim_edilenler)
    print("Kalan:", kalan_sehirler())

from map_uid import teslim_et, teslim_edilenler, kalan_sehirler

# (açıklama, okunan UID, beklenen sonuç)
TEST_VERISI = [
    ("Ankara ilk teslim",         "04A1B2C3",   "TESLIM_OK"),
    ("Ankara ikinci teslim",      "04A1B2C3",   "RED_SEHIR_DOLU"),
    ("Küçük harfli UID",          "04d4e5f6",   "TESLIM_OK"),
    ("Boşluklu UID",              "  0411AA22", "TESLIM_OK"),
    ("Geçersiz kart 1",           "FFFFFFFF",   "RED_BILINMEYEN_UID"),
    ("Geçersiz kart 2",           "00000000",   "RED_BILINMEYEN_UID"),
    ("Boş okuma",                 "",           "HATA_BOS_UID"),
    ("Sadece boşluk",             "   ",        "HATA_BOS_UID"),
    ("Konya ilk teslim",          "04BB33CC",   "TESLIM_OK"),
    ("Adana ilk teslim",          "0444DD55",   "TESLIM_OK"),
    ("İzmir tekrar (küçük harf)", "04d4e5f6",   "RED_SEHIR_DOLU"),
    ("Eksik haneli UID",          "04A1B2C",    "RED_BILINMEYEN_UID"),
]

teslim_edilenler.clear()   # testlere temiz bir sahayla başla

gecen = 0
for no, (aciklama, uid, beklenen) in enumerate(TEST_VERISI, start=1):
    gercek = teslim_et(uid)
    if gercek == beklenen:
        durum = "PASS"
        gecen += 1
    else:
        durum = "FAIL"
    print(f"{no:2}. {durum}  {aciklama:26} beklenen={beklenen:20} gerçek={gercek}")

# Son kontrol: tüm şehirler dolmuş olmalı
if kalan_sehirler() == []:
    print("    PASS  Tüm şehirler dolu")
    gecen += 1
else:
    print("    FAIL  Kalan şehir var:", kalan_sehirler())

toplam = len(TEST_VERISI) + 1
print(f"\nSonuç: {gecen}/{toplam} test geçti")