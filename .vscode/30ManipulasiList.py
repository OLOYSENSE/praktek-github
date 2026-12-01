## Operasi

# index   0(-3)   1(-2)   2(-1)
data = ["ucup", "otong", "dudung"]

# mengambil data dari list ini
data_0 = data[0]
print(f"data pertama (index 0) = {data_0}")

data_terakhir = data[-1]
print(f"data terakhir (index -1) = {data_terakhir}")

data_ucup = data[-3]
print(f"data ucup = {data_ucup}")

# mengambil info jumlah data dalam list
panjang_data = len(data)
print(f"panjang data = {panjang_data}")

## Manipulasi data list

# menambahkan item pada list sesuai posisi
print(f"data sebelum ditambah = \n{data}")

data.insert(1, "asep")
print(f"data sesudah ditambah = \n{data}")

# menambahkan item pada akhir list
data.append("Djajang")
print(f"data sesudah ditambah lagi = \n{data}")

# menambah list dengan list lain
data_baru = ["Ujang", "Usep", "Dadang"]
data.extend(data_baru)
print(f"data gabungan = \n{data}")

# merubah data dari list
# kita ubah data 2 menjadi michael
data[2] = "Michael"
print(f"data sesudah diubah = \n{data}")

# meremove data dari list
data.remove("Ujang") # huruf harus sesua dengan data yang ada di list, meskipun abjadnya
print(f"data sesudah dihapus = \n{data}")

# meremove data paling belakang
data_akhir = data.pop()
print(f"data sesudah dihapus paling belakang = \n{data}")

print(data_akhir) # menampilkan data yang dihapus dari list