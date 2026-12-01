# Episode input user

# Data yang dimasukkan pasti string
data = input("Masukkan data: ")

print("Data = ", data,", type =", type(data))

# jika kita ingin mengambil int, maka
angka = float(input("Masukkan angka: "))
angka = int(input("Masukkan angka: "))

print("Angka = ", angka, ", type =", type(angka))

# jika kita ingin mengambil boolean, maka
biner = bool(int(input("Masukkan nilai boolean: "))) # karena input pasti string, maka kita harus mengubahnya ke int terlebih dahulu, baru ke boolean

print("Boolean = ", biner, ", type =", type(biner))