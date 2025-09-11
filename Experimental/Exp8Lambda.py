print('Welcome back, bro')
def say_hello(nama):


#lambda untuk menulis fungsi yng ringkas dengan 1 baris saja
#sering disebut juga fungsi anonim (tanpa nama)
say_hello('fazin')
say_hello('faqih')
say_hello_mini('harun')




#contoh penerapan lambda dengan higher-order function 
jajan_pekanan=[5000,2000,3000,4000,8000,90000]

#sorted -> mengurutkan data
urutkan_uang=sorted(jajan_pekanan)
urutkan_uang_terbalik=sorted(jajan_pekanan, reverse=True)#kalau False, gak usah ditulis
print(f'urutan uang: {urutkan_uang}')
print(f'urutan uang terbalik: {urutkan_uang_terbalik}')

#map () -> mentransformasi data
kurangi_uang=map(lambda uang: uang-5000, jajan_pekanan)

#list() mengubah data objek map mnjdi bntk list
list_kurangin_uang=list(kurangi_uang)
print(f'Map uang berkurang: {list_kurangin_uang}')