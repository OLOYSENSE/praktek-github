# operator dalam bentuk methods

## merubah case dari string

# merubah semua ke upper case

salam = "bro!"
print("normal = " + salam)
salam = salam.upper()
print("upper = " + salam)

# merubah semua ke lower case
alay = "aKu KeCe AbieezZzZZZZZ"
print("normal = " + alay)
alay = alay.lower()
print("lower = " + alay)

## pengecekan dengan isX method

# contoh untuk pengecekan lower case
salam = "sist"
apakah_lower = salam.islower() # hasilnya bool
print(salam + " is lower = " + str(apakah_lower))
apakah_upper = salam.isupper()
print(salam + " is upper = " + str(apakah_upper))

# isalpha() <-- untuk mengecek semuanya huruf
password = "Jurangmangu12"
apakah_alpha = password.isalpha()
print(password + " is alpha = " + str(apakah_alpha))

# isalnum() <-- huruf dan angka
sandi = "Kotak90"
apakah_num = sandi.isalnum()
print(sandi + " is alnum = " + str(apakah_num))

# isdecimal() <-- angka saja
Pin = '987654'
apakah_desimal = Pin.isdecimal()
print(Pin + " is decimal = " + str(apakah_desimal))

# isspace() <-- spasi, tab, newline, \n
Kalimat = "Akuadalahpython"
apakah_space = Kalimat.isspace()
print(Kalimat + " is space = " + str(apakah_space))

# istitle() <-- semua kata dimulai dengan huruf besar

judul = "It Is Okay Not To Be Okay"
cek_judul = judul.istitle() # hasil bool
print(judul + " is title = " + str(cek_judul))

judul = "It's Okay Not To Be Okay"
cek_judul = judul.istitle() # hasil bool
print(judul + " is title = " + str(cek_judul))

judul = "It Is okay Not To Be Okay"
cek_judul = judul.istitle() # hasil bool
print(judul + " is title = " + str(cek_judul))

## ngecek komponen startwith() endswith() <-- keren
cek_start = "Sangjangnim Oppa".startswith("Sangjangnim")
print("start = " + str(cek_start))

cek_end = "Sangjangnim Oppak".endswith("Oppak")
print("end = " + str(cek_end))

## penggabungan komponen join() split()
pisah = ['aku','sayang','kamu']
gabungan = ','.join(pisah) # fungsi koma adalah untuk pemisah
print(pisah)
print(gabungan)

gabungan = ' '.join(pisah) # fungsi spasi adalah untuk pemisah
print(gabungan)

gabungan = ' ehm '.join(pisah) # fungsi ehm adalah untuk pemisah
print(gabungan)

gabungan = "akuehmsayangehmkamu"
print(gabungan.split('ehm'))

# alokasi karakter
print(5*"=" + "data" + "="*5)

## alokasi karakter menggunakan rjust(), ljust(), center()

kanan = "kanan".rjust(10)
print("'"+kanan+"'")

kiri = "kiri".ljust(10)
print("'"+kiri+"'")

tengah = "tengah".center(10)
print("'"+tengah+"'")

tengah = "tengah".center(20,"@") # jika ingin menggunakan abjad lain selain spasi
print("'"+tengah+"'")

# kebalikannya -> strip()
tengah = tengah.strip("@") # menghilangkan tanda @
print("'"+tengah+"'")