print('struktur data')
print('=====LIST=====')
#list [] urut,diubah,duplikat
daftar_game=[
    'GOW',#index 0
    'SM',#index 1
    'TF2'#index 2
]
#akses isi list game dngn index
print("isi library game", daftar_game)
print("game ke 1:", daftar_game[0])
print("game ke 2:", daftar_game[1])

#mengubah isi/nilai
daftar_game[1]='555'

#"append" tambah game/item baru ke akhir list
daftar_game.append("Qwert")
daftar_game.append("Smite")
print("isi library skrg:", daftar_game)
print("game ke 4:", daftar_game[3])

#"insert" tambah game/item baru ke terserah ke berapa list
daftar_game.insert(2, 'HiFi')
print(daftar_game)

#"remove" hapus game/item dari list library
daftar_game.remove("Qwert")
print("isi game library akhir:", daftar_game)

#"pop" hapus berdasar index
daftar_game.pop(3)

#"len" mencari panjang list
print(len(daftar_game))

#cara cetak list dengan looping
for library in daftar_game: # nama nya bisa bebas
    print(library) 


print('=======TUPLE======')
#tuple() urut,TDK diubah,blh duplikat
ttl=("Bekasi", 5, "MARET", 2099)
print("tmpt tnggl lahir qwert:", ttl)

# [no_index] akses data tuple
print("Tempat:", ttl[0])
print("Tanggal:", ttl[1])
print("Bulan:", ttl[2])
print("Tahun:", ttl[3])

# akses bulan (posisi index) : lalu batas akhir item nya
print("Bulan tahun:", ttl[2:4])

#unpacking tuple ke varian  baru
#mengikuti urutan item
tmpat_lahir,tnggal_lahir,bulan_lahir,tahun_lahir=ttl


#list multi-dimensi
list_game=([
    ["DB2","SM","DB"], #index 0
    ["WFC","FOC","TF3"],# index 1
    ["IOP","RNG","GV"],# index 2
])
#cara akses game GV
print(list_game[2:3])

#dictionary[k:v] -> {key:value} / {kunci:isi} jika disbutkan "kuncinya" akan ditampilkan "isinya"
#Set -> {} -> tidak berurutan, berubah, tidak duplikat
game_ryu={'spiderman','god of war','tmnt'}
game_orkay={'tf2','transformers','retro'}
#cara menambah
game_ryu.add('zelda')
game_orkay.add('mario')
#cara menghapus
game_ryu.remove('tmnt')

print('game ryu: ',game_ryu)
print('game orang lain: ',game_orkay)
game_gabungan=game_ryu | game_orkay # | -> (or) atau
print('daftar game: ',game_gabungan)
#for (loop) untuk mengeluarkan isi game, gunakan list [] dahulu lalu kasih "enter"
for game in game_gabungan:
    print(game)
    print('----> transfer data ',game,' ke ps5')

#for key,value in game_gabungan:
 #   print(f[key] -> [value])

kamus_anime={
    'dragon_ball': 'goku',
    'naruto': 'sasuke',
    'kamen_rider':{
        'geats' : 'keiwa',
        'build' : 'sento'
        }
}
print('Kamus anime:', kamus_anime)
print('MC dragon ball:', kamus_anime['dragon_ball'])
print('MC kamen rider:', kamus_anime['kamen_rider'])
#nambah item baru ke dictionary
kamus_anime['naruto']='shikamaru'
print('MC naruto:',kamus_anime['naruto'])

#nested dictionary
kelas={
    'siswa1' : {
        'nama' : 'fajar',
        
    }
}

