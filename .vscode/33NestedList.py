data_0 = [1,2]
data_1 = [3,4,5]

data_list_biasa = [1,2,3,4]

print(f"list biasa: {data_list_biasa}")

list_2d = [data_0, data_1, data_list_biasa, 6,7]

print(f"list 2d: {list_2d}")

# contoh penggunaan


peserta_0 = ["Andi",25,"laki-laki"]
peserta_1 = ["Otong",10,"laki-laki"]
peserta_2 = ["Siti",50,"perempuan"]

list_peserta = [peserta_0, peserta_1, peserta_2]

print(f"list peserta: {list_peserta}")

for peserta in list_peserta:
    print(f"nama\t\t: {peserta[0]}")
    print(f"umur\t\t: {peserta[1]}")
    print(f"jenis kelamin\t: {peserta[2]}")


# dengan reference

list_copy = list_peserta.copy()
print(f"list copy: {list_copy}")
peserta_0[0] = "Michael"
print(f"list copy: {list_copy}")
print(f"list peserta: {list_peserta}")