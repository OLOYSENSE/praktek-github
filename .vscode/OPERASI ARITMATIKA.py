# OPERASI ARITMATIKA

a = 2
b = 4

# Operasi Tambah +
hasil = a + b
print(a,'+',b, '=', hasil)

# Operasi Pengurangan -
hasil = a - b
print(a,'-',b, '=', hasil)

# Operasi Perkalian *
hasil = a * b
print(a,'*',b, '=', hasil)

# Operasi Pembagian /
hasil = a / b
print(a,'/',b, '=', hasil)

# Operasi eksponen (pangkat) **
hasil = a ** b
print(a,'**',b, '=', hasil)

# Operasi modulus (sisa pembagian) %
hasil = a % b
print(a,'%',b, '=', hasil)

# Operasi floor division (pembagian bulat) //
hasil = a // b
print(a,'//',b, '=', hasil)

# prioritas operasi, operational precedence
'''
    1. kurung ()
    2. eksponen **
    3. perkalian *, pembagian /, modulus %, floor division //
    4. penjumlahan +, pengurangan -
'''

x = 3
y = 2
z = 4

hasil = x ** y * z + x / y - y % z // x
print(x, '**', y, '*', z, '+', x, '/', y, '-', y, '%', z, '//', x, '=', hasil)

hasil = x + y * z
print(x, '+', y, '*', z, '=', hasil)
# kurung akan mengambil langkah paling pertama
hasil = (x + y) * z
print('(', x, '+', y, ')', '*', z, '=', hasil) v 