import json
#tambahkan module 'json' dengan 'import'
print('Materi 12 - FILE HANDLING JSON')
print('-------READ JSON--------')
file_path_json=r"\CODING\Experimental\Exp12\Exp12.json"
with open (file_path_json, "r") as file_materi:
    #json.load() -> membaca isi file json
    data_materi=json.load(file_materi)
    #akses data json dengan 'key' nya
    print (f"Judul berkas : {data_materi['title']}")
    print (f"Total Kelas A : {data_materi['total']}")
    print (f"Status Santri : {data_materi['status_santri']}")
    print (f"Status Kelulusan: {data_materi['status_lulus']}")
    #ekstrak data list dengan for loop
    for pelajaran in data_materi['pelajaran']:
        print(f"--> {pelajaran}")
    #object semua data array of objects surah
    #di python di sebut juga list of dictionary
    #keys surah : no,nama,ayat,turun
    print("-" * 50)# gandakan simbol dng perkalian
    print("| No | Nama Surah | Ayat | Tempat Turun |")
    print("-" * 50)
    for surah in data_materi['surah']:
        print(f"| {surah['no']} | {surah['nama']} | {surah['ayat']} | {surah['turun']} | ")