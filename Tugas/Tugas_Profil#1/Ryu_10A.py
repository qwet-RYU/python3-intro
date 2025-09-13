print('Assalamualaikum, Brother!')
#profil
print('isi datanya yaa!')
name=input('Nama:')
age=int(input('Tahun Lahir:'))
kelas=input('Kelas:')
dream=input('Cita-cita Impian:')
hoby=input('Hobi kesukaan:')
bljr=input('suka belajar pagi atau malam?')

#tipe gaya
print('Pilih Tipe Gaya Digital Kamu!')
profil_digital=[
    "1.WIBU",
    "2.GAMER",
    "3.KUTU BUKU",
    "4.PROGRAMMER",
    "5.NOLEP"
]
for profil in profil_digital:
    print(profil)
tipe = int(input("Kamu yang nomor berapa?"))
#1
if tipe==1:
    anim=input('Sering nonton anime apa?')
    print('Bau bawang coy, ada penyuka', anim,'. Alamak Takoetnyoooo')
#2
elif tipe==2:
    game=input('Sukanya main Game apa?')
    print('Widih, kamu pasti ProPlayer di', game,". GG GAMING")
#3
elif tipe ==3:
    nerd=input('Kamu suka baca Buku apa?')
    print('Tiap hari dan dimanapun pasti suka baca', nerd,". So Bakso")
#4
elif tipe==4:
    code=input('Sering ngoding pake bahasa program apa?')
    print('Pasti sering begadang buat nyelesain projek', code ,', iya kan?')
#5
else:
    print('Gak ada tujuan hidup :(')

#hasil output
print('========PROFIL========')
print('Nama:',   (name))
print('Tahun Lahir:',   (age))
print('Kelas:',   (kelas))
print('Hobi:',   (hoby))
print('Cita-cita:',   (dream))
print('Suka Belajar pas:',   (bljr))
date=2025
umur=date-age
print('Umur:', umur ,"tahun")


print('=== TIPE DIGITAL ===')
print('')
print()
print('Komentar:' ,)


print('=== FUN CHECK ===')
bau=input('Teman sebelah bau? ya/tidak')
if bau=='ya':
    print('Aduh... kasih pewangi dong, darurat nasional nih')
else:
    print('Fiuh, aman sob')

print('=====================================')