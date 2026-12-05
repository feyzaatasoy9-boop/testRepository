def valid_pulse(us):
    return 1000<=us<=2000

def classify_pulse(us):
    if not valid_pulse(us):
        return "GEÇERSİZ"
    if us<1300:
        return "DÜŞÜK"
    if us<=1700:
        return "ORTA"
    return "YÜKSEK"


SEHIRLER={
    1: "Ankara",
    2: "İzmir",
    3: "Bursa",
    4: "Konya",
    5: "Adana",
}
def select_city(sehir_id):
    if sehir_id in SEHIRLER:
        return SEHIRLER[sehir_id]
    return None

print("valid_pulse(1500) =", valid_pulse(1500))   # True
print("valid_pulse(900)  =", valid_pulse(900))    # False
print("valid_pulse(2000) =", valid_pulse(2000))   # True

for deger in [900,1000,1299,1300,1700,1701,2100]:
    print(deger,"->",classify_pulse(deger))

print("select_city(3) =", select_city(3))   # Bursa
print("select_city(9) =", select_city(9))   # None

sonuc = select_city(9)
if sonuc is None:
    print("Bu ID'ye ait şehir yok, koli geçersiz.")

def battery_ok(voltaj):
 if voltaj>=7.0:
     return True
 else :
      return False

print(battery_ok(6.5))
print(battery_ok(7.0))
 
print(battery_ok(8.2))