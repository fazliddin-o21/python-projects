#Vazifa 1:
#foydalanuvchidan yoshini kiritishni so'raydigan dastur yozing. Agar yosh 18 dan kichik bo'lsa,
#  "Siz voyaga yetmagan ekansiz." degan xabarni ko'rsating. Aks holda, "Siz voyaga yetgansiz."
#  degan xabarni ko'rsating.

yosh = int(input("Yoshingizni kiriting: "))
if yosh < 18:
   print("Siz voyaga yetmagan ekansiz.")
else:
   print("Siz voyaga yetgansiz.")
   print(yosh)
#Vazifa 2:
#Berilgan sonning musbat, manfiy yoki nol ekanligini tekshiradigan dastur yarating.
#Foydalanuvchidan biror son kiriting va kiritilgan songa mos ravishda tegishli xabarni ko'rsating

son = float(input("Iltimos, biror son kiriting: "))
if son > 0:
   print("Kiritilgan son musbat.")
elif son < 0:
   print("Kiritilgan son manfiy.")
else:
   print("Kiritilgan son nolga teng.")
   print(son)
 #   Vazifa 3:
#Berilgan matnning haqiqiy elektron pochta manzili ekanligini tekshiradigan dastur yarating. Foydalanuvchidan elektron pochta manzilini kiriting va unda 
#"@" belgisi va haqiqiy domen nomi bor yoki yo'qligiga qarab,
#bu haqiqiy manzil ekanligi yoki yo'qligini ko'rsating
email = input("Iltimos, elektron pochta manzilingizni kiriting: ")
if "@" in email and "." in email.split("@")[-1]:
   print("Bu haqiqiy elektron pochta manzili.")
else:
   print("Bu haqiqiy elektron pochta manzili emas.")
   print(email)
       #Vazifa 4:
#Foydalanuvchidan uchta sonni kiritishni so'raydigan va eng katta sonni ko'rsatuvchi dastur yozing.
son1 = float(input("Birinchi sonni kiriting: "))
son2 = float(input("Ikkinchi sonni kiriting: "))  
son3 = float(input("Uchinchi sonni kiriting: ")) 
if son1 >= son2 and son1 >= son3:
    print("Eng katta son:", son1)
elif son2 >= son1 and son2 >= son3:
    print("Eng katta son:", son2)
else:
    print("Eng katta son:", son3)
    print(son1, son2, son3)
    
# Vazifa 5:
# Berilgan belgining unli yoki undosh harf ekanligini tekshiradigan dastur yarating. Foydalanuvchidan biror belgi kiriting va kiritilgan belgiga mos ravishda tegishli xabarni ko'rsating.
belgi = input("Iltimos, biror belgi kiriting: ")
if belgi.lower() in 'aeiou':
    print("Kiritilgan belgi unli harf.")   
else:
    print("Kiritilgan belgi undosh harf.")
    print(belgi)    
#              Vazifa 6:
# Pochta paketining og'irligiga qarab yetkazib berish narxini hisoblaydigan dastur yarating.
# Foydalanuvchidan og'irlikni kiriting va quyidagi shartlar asosida yetkazib berish narxini ko'rsating:
# Agar og'irlik 1 kg dan kam bo'lsa, narx 5 dollar.
# Agar og'irlik 1 kg dan 5 kg gacha bo'lsa, narx 10 dollar.
# Agar og'irlik 5 kg dan yuqori bo'lsa, narx 20 dollar.
ogirlik = float(input("Paketning og'irligini kiriting (kg): "))
if ogirlik < 1:
    narx = 5
elif ogirlik <= 5:
    narx = 10
else:
    narx = 20
print("Yetkazib berish narxi:", narx, "dollar")
print(ogirlik)
# Vazifa 7:
# Berilgan sonning juft yoki toq ekanligini aniqlaydigan dastur yozing.
# Foydalanuvchidan biror son kiriting va sonning juft yoki toq ekanligini ko'rsating.
son = int(input("Iltimos, biror son kiriting: "))
if son % 2 == 0:
    print("Kiritilgan son juft.")
else:
    print("Kiritilgan son toq.")
    print(son)


# Vazifa 8:
# Savdo hajmiga qarab bonus miqdorini hisoblaydigan dastur yarating. Foydalanuvchidan savdo hajmini kiriting va quyidagi shartlar asosida bonus miqdorini ko'rsating:
# Agar hajm $1000 dan kam bo'lsa, bonus hajmning 5% ni tashkil qiladi.
# Agar hajm $1000 dan katta (kirmaydi) va $5000 dan kichik yoki teng bo'lsa, bonus hajmning 10% ni tashkil qiladi.
# Agar hajm $5000 dan katta bo'lsa, bonus hajmning 15% ni tashkil qiladi.
hajm = float(input("Iltimos, savdo hajmini kiriting (dollar): "))
if hajm < 1000: 
    bonus = hajm * 0.05
elif hajm <= 5000:
    bonus = hajm * 0.10
else:
    bonus = hajm * 0.15
print("Bonus miqdori:", bonus, "dollar")
print(hajm)
# Vazifa 9:
# Talabaning balliga qarab bahoni aniqlaydigan dastur yozing
# Foydalanuvchidan talabaning ballini kiriting va quyidagi shartlar asosida bahoni ko'rsating:
# Agar ball 90 dan yuqori bo'lsa, baho "A".     
# Agar ball 80 dan yuqori (kirmaydi) va 90 dan kichik yoki teng bo'lsa, baho "B".
# Agar ball 70 dan yuqori (kirmaydi) va 80 dan kichik
# yoki teng bo'lsa, baho "C".
# Agar ball 60 dan yuqori (kirmaydi) va 70 dan kichik
# yoki teng bo'lsa, baho "D".
# Agar ball 60 dan kichik yoki teng bo'lsa, baho "F".
ball = float(input("Iltimos, talabaning ballini kiriting: "))
if ball > 90:
    baho = "A"
elif ball > 80:
    baho = "B"
elif ball > 70:
    baho = "C"
elif ball > 60:
    baho = "D"
else:
    baho = "F"
print("Talabaning bahosi:", baho)
print(ball)

