# Latihan perulangan mambuat segitiga

sisi = 10

# 1. Menggunakan for

# dummy variabel
print("awal for")
count = 1
for i in range(sisi):
    print("*"*count)
    count += 1

print("akhir dari for")
# 2. Mwnggunakan while

print("awal while")
count = 1
while True:
    print("*"*count)
    count += 1

    if count > sisi:
        break

print("akhir while")

# 3. Hanya ganjil saja

print("awal while")
count = 1
while True:
    if count%2:
        # print jika ganjil
        print("*"*count)
        count += 1
    else:
        # akan kembali ke atas jika genap
        count += 1
        continue

    # akan break jika count melebihi sisi
    if count > sisi:
        break

print("akhir while")

# 4. segitiga sama kaki

print("awal while")
count = 1
spasi = int(sisi/2)

while True:
    if count%2:
        # print jika ganjil
        print(" "*spasi, "*"*count)
        spasi -= 1
        count += 1
    else:
        # akan kembali ke atas jika genap
        count += 1
        continue

    # akan break jika count melebihi sisi
    if count > sisi:
        break
while True:
    if count%2:
        # print jika ganjil
        spasi += 1
        print(" "*spasi, "*"*count)
        count -= 1
    else:
        # akan kembali ke atas jika genap
        count -= 1

    # akan break jika count sama dengan 0
    if count == 0:
        break

print("akhir while")

# ketupat

for i in range(5, 0, -1):
    print(" "*(5-i), end=" ")
    for x in range(i):
        print("+", end=" ")
    print()




