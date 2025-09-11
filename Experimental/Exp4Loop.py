#loop for in
for number in range(0,10):
    print('Assalamualaikum ke-',number)
    print('walaikumsalam ke-',number)
print('ilalliqo')#ini diluar loop
#0,10 itu dri 1 sampai 9, hrs dri 0

#loop huruf berjejer dan string
nickname='RyuTheDragonBoy'
for word in nickname:
    print(word,"Next==>")

#while loop hingga kondisi terpenuhi
#segitiga siku-siku "&"
angka=1 #angka awal
limit=10 #angka akhir
while(angka<limit):  #berarti tambahkan terus "angka" hingga "limit" jika "limit" lbh besar 
    print("&"*angka)
    angka +=1#ini penting buat bisa berhenti Run!
    #+=1 berarti nambah 1