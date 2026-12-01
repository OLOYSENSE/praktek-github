data = "ini adalah string"
print(data)
print(type(data))

# 1. Cara membuat string

'''
    1. dengan menggunakan single quote '...'
    2. dengan menggunakan double quote "..."
'''

data = 'Menggunakan single quote'
print(data)

data = "Menggunakan double quote"
print(data)

print('"halo, apa kabar?"')
print("'halo, apa kabar?'")
print("ini adalah hari jum'at")

# 2. Menggunakan tanda \

# Membuat tanda ' menjadi string
print('mari sholat jum\'at')
print('g\'day, isn\'t it?')

# Backslash
print("C:\\user\\Ucup")

# tab
print("Ucup\t\t\tOtong, jauhan")

# Backspace
print("Ucup \botong, jadi deketan")

# Newline
print("Baris pertama.\nbaris kedua") # LF -> line feed -> unix, macos, linux
print("Baris pertama.\rbaris kedua") # CR -> carriage return -> commodore, acorn, lisp
print("Baris pertama.\r\nbaris kedua") # CRLF -> line feed carriage return -> dipakai oleh windows

# 3. String literal atau raw

# hati-hati
print('C:\new folder') # akan salah pathnya
print('C:\\new folder')

# menggunakan raw string
print(r'C:\new folder')

# multiline literal string
print("""
Nama : Ucup
Kelas : 2 SD
""")

# multiline literal string dan RAW
print(r"""
Nama : Ucup
Kelas : 2 SD\new normal
website : www.ucup.com/newID
""")
