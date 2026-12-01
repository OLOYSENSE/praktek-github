Data_angka = [1,5,1,4,3,2,4,3,2,3,7,8,9,0]
print(f"Data angka: \n{Data_angka}")

# count data

jumlah_data_4 = Data_angka.count(4)
jumlah_data_3 = Data_angka.count(3)

print(f"Jumlah data 4: {jumlah_data_4}")
print(f"Jumlah data 3: {jumlah_data_3}")

# ambil posisi data

data = ["Ucup","Otong","Dudung","Ujang"]

print(f"Data = {data}")

index_dudung = data.index("Dudung")
index_ucup = data.index("Ucup")

print(f"index si Dudung: {index_dudung}")
print(f"index si Ucup: {index_ucup}")

# data.index("Usep") # akan error karena data Usep tidak ada di list

# mengurutkan list
print(f"Data angka sebelum sort = {Data_angka}")
Data_angka.sort()
print(f"Data angka setelah sort = {Data_angka}")

print(f"Data = {data}")
data.sort()
print(f"Data setelah sort = {data}")

# balik listnya
Data_angka.reverse()
data.reverse()
print(f"Data angka dan data setelah dibalik = \n{Data_angka} \n{data}")