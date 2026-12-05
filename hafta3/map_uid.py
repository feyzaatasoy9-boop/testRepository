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