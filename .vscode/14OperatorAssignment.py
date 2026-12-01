# Operasi yang dapat dilakukan dengan operator assignment
# Operasi ditambah dengan assignment

a1 = 5 # adalah assignment
print("Nilai a1 =", a1)

a2 = a1 + 1 # adalah operasi ditambah dengan assignment
print("Nilai a2 setelah ditambah 1 =", a2)

a1 += 1 # adalah operasi ditambah dengan assignment (disingkat) a1 = a1 + 1
print("Nilai a1 setelah ditambah 1 =", a1)

a1 -= 2 # adalah operasi dikurangi dengan assignment (disingkat) a1 = a1 - 2
print("Nilai a1 setelah dikurangi 2 =", a1)

a1 *= 5 # adalah operasi dikali dengan assignment (disingkat) a1 = a1 * 5
print("Nilai a1 setelah dikali 5 =", a1)

a1 /= 2 # adalah operasi dibagi dengan assignment (disingkat) a1 = a1 / 2, auto jadi float
print("Nilai a1 setelah dibagi 2 =", a1)

b = 10
print("\nNilai b =", b)

# modulus floor division
b %= 3 # adalah operasi modulus dengan assignment (disingkat) b = b % 3
print("Nilai b setelah dimodulus 3 =", b)

b = 10
print("\nNilai b =", b)

b //= 3 # adalah operasi pembagian bulat dengan assignment (disingkat) b = b // 3
print("Nilai b setelah dibagi 3 =", b)

# pangkat atau eksponen
a = 5
print("\nNilai a =", a)

a **= 2 # adalah operasi pangkat dengan assignment (disingkat) a = a ** 2
print("Nilai a setelah dipangkat 2 =", a)

# Operasi bitwise
# OR
c = True
print("\nNilai c =", c)
c |= False
print("Nilai c setelah operasi OR dengan False =", c)
c = False
print("Nilai c =", c)
c |= False
print("Nilai c setelah operasi OR dengan False =", c)

# AND
c = True
print("\nNilai c =", c)
c &= False
print("Nilai c setelah operasi AND dengan True =", c)
c = True
print("Nilai c =", c)
c &= True
print("Nilai c setelah operasi AND dengan False =", c)

# XOR
c = True
print("\nNilai c =", c)
c ^= False
print("Nilai c setelah operasi XOR dengan False =", c)
c = True
print("Nilai c =", c)
c ^= True
print("Nilai c setelah operasi XOR dengan True =", c)

# Geser geser
d = 0b0100
print("\nNilai d =", format(d, '04b'))
d >>= 2
print("Nilai d >> 2, nilai d menjadi =", format(d, '04b'))
d <<= 1
print("Nilai d << 1, nilai d menjadi =", format(d, '04b'))