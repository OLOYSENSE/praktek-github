# looping dari list

# for loop
print("for loop")
kumpulan_angka = [4,3,2,5,6,1]

for angka in kumpulan_angka:
    print(f"print = {angka}")

peserta = ["ucup", "otong", "dudung", "diding"]

for nama in peserta:
    print(f"print = {nama}")

# foor loop dan range
print("\nfor loop and range")
kumpulan_angka = [10,5,4,2,6,5]

panjang = len(kumpulan_angka)

for i in range(panjang):
    print(f"angka ke-{i} = {kumpulan_angka[i]}")

# while
print("\nwhile loop")
kumpulan_angka = [10,5,4,2,6,5]

panjang = len(kumpulan_angka)
i = 0

while i < panjang:
    print(f"angka ke-{i} = {kumpulan_angka[i]}")
    i += 1

# list comprehension
print("\nlist comprehension")

data = ["ucup",1,2,3,"otong"]

[print(f"data = {i}") for i in data]

kumpulan_angka = [10,5,4,2,6,5]

angka_kuadrat = [i**2 for i in kumpulan_angka]
print(f"angka kuadrat = {angka_kuadrat}")

# enumerate
print("\nfor loop and enumerate")
data_list = ["ucup",1,2,3,"otong"]

for index,data in enumerate(data_list):
    print(f"index = {index}, data = {data}")    