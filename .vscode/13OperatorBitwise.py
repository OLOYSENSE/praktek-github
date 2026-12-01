# episode operator bitwise, operasi biner, binary

a = 9
b = 5

# bitwise OR (|)
c = a | b
print('\n========OR========')
print('nilai a:', a, 'binary:      ', format(a, '08b'))
print('nilai b:', b, 'binary:      ', format(b, '08b'))
print('-----------------------------------(|)')
print('nilai c (OR):', c, 'binary:', format(c, '08b'))

# bitwise AND (&)
c = a & b
print('\n========AND========')
print('nilai a:', a, 'binary:      ', format(a, '08b'))
print('nilai b:', b, 'binary:      ', format(b, '08b'))
print('-----------------------------------(&)')
print('nilai c (AND):', c, 'binary:', format(c, '08b'))

# bitwise XOR (^)
c = a ^ b
print('\n========XOR========')
print('nilai a:', a, 'binary:      ', format(a, '08b'))
print('nilai b:', b, 'binary:      ', format(b, '08b'))
print('-----------------------------------(^)')
print('nilai c (XOR):', c, 'binary:', format(c, '08b'))

# bitwise NOT (~)
c = ~a
print('\n========NOT========')
print('nilai a:', a, 'binary:      ', format(a, '08b'))
print('-----------------------------------(~)')
print('nilai c (NOT):', c, 'binary:', format(c, '08b'))

# kalau mau benar-benar di flip nilai
print('-----------------------------------(^)')
d = 0b00001001
e = 0b11111111
print('nilai (XOR):', e^d, 'binary:', format(e^d, '08b'))

# shifting

# shift right (>>)
c = a >> 1
print('\n========>>========')
print('nilai a:', a, 'binary:      ', format(a, '08b'))
print('-----------------------------------(>>)')
print('nilai c (>>):', c, 'binary:', format(c, '08b'))

# shift left (<<)
c = a << 1
print('\n========<<========')
print('nilai a:', a, 'binary:      ', format(a, '08b'))
print('-----------------------------------(<<)')
print('nilai c (<<):', c, 'binary:', format(c, '08b'))
