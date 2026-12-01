# Operasi Komparasi

# setiap hasil dari operasi komparasi adalah boolean (True atau False)

# >, <, >=, <=, ==, !=, is, is not

a = 4
b = 2

# lebih besar dari >
print('==== Lebih Besar Dari (>) ====')
Hasil = a > 3
print(a, '>', 3, '=', Hasil)
hasil = b > 3
print(b, '>', 3, '=', hasil)
hasil = b > 2
print(b, '>', 2, '=', hasil)

# kurang dari <
print('==== Lebih Besar Dari (<) ====')
Hasil = a < 3
print(a, '<', 3, '=', Hasil)
hasil = b < 3
print(b, '<', 3, '=', hasil)
hasil = b < 2
print(b, '<', 2, '=', hasil)

# lebih besar dari sama dengan >=
print('==== Lebih Besar Dari Sama Dengan (>=) ====')
Hasil = a >= 3
print(a, '>=', 3, '=', Hasil)
hasil = b >= 3
print(b, '>=', 3, '=', hasil)
hasil = b >= 2
print(b, '>=', 2, '=', hasil)

# kurang dari sama dengan <=
print('==== Kurang Dari Sama Dengan (<=) ====')
Hasil = a <= 3
print(a, '<=', 3, '=', Hasil)
hasil = b <= 3
print(b, '<=', 3, '=', hasil)
hasil = b <= 2
print(b, '<=', 2, '=', hasil)

# sama dengan ==
print('==== Sama Dengan (==) ====')
Hasil = a == 4
print(a, '==', 4, '=', Hasil)
hasil = b == 2
print(b, '==', 2, '=', hasil)

# tidak sama dengan (!=)
print('==== Tidak Sama Dengan (!=) ====')
Hasil = a != 4
print(a, '!=', 4, '=', Hasil)
hasil = b != 3
print(b, '!=', 3, '=', hasil)

# 'is' sebagai komparasi object identity
print('==== Object Identity (is) ====')
x = 5 # ini adalah assignment membuat object
y = 5
print('nilai x =,', x, 'id =', hex(id(x)))
print('nilai y =,', y, 'id =', hex(id(y)))
print('x is y =', x is y)

x = 5 # ini adalah assignment membuat object
y = 6
print('nilai x =,', x, 'id =', hex(id(x)))
print('nilai y =,', y, 'id =', hex(id(y)))
print('x is y =', x is y)

# 'is not' sebagai komparasi object identity
print('==== Object Identity (is not) ====')
x = 5 # ini adalah assignment membuat object
y = 5
print('nilai x =,', x, 'id =', hex(id(x)))
print('nilai y =,', y, 'id =', hex(id(y)))
print('x is not y =', x is not y)

x = 5 # ini adalah assignment membuat object
y = 6
print('nilai x =,', x, 'id =', hex(id(x)))
print('nilai y =,', y, 'id =', hex(id(y)))
print('x is not y =', x is not y)