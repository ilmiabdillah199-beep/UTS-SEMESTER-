kalimat = input("masukan kalimatnya i")
huruf = ""

kalimat = kalimat.lower()

jumlah = 0

for karekter in kalimat:
    if karekter:
       jumlah +=1
print (f"jumlah kalimat dalam text adalah : {jumlah}")