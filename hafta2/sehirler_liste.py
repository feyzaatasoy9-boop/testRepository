sehirler=["Ankara","İzmir","Bursa","Konya","Adana"]
durumlar=["boş","dolu","boş","boş","dolu"]
print("-----Şehir durumları----")
for i in range(len(sehirler)):
    print(sehirler[i],"->",durumlar[i])

dolu_sayisi=0
for d in durumlar:
    if d=="dolu":
        dolu_sayisi=dolu_sayisi+1
print("Dolu şehir sayısı:",dolu_sayisi)
hedef=input("Hedef şehir:")
if hedef not in sehirler:
    print ("Bilinmeyen şehir")
else:
    sira=sehirler.index(hedef)
    if durumlar[sira]=="dolu":
        print(hedef,"Dolu,koli bırakılmaz")
    else :
        print(hedef,"Boş,teslim edilebilir")