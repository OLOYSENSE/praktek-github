# --- LIST ---

# Kumpulan data numbers
data_angka = [1, 5, 2, 3]
print(data_angka)

# Kumpulan data strings
data_string = ['satu', "dua", "tiga"]
print(data_string)

# Kumpulan data boolean
data_boolean = [True, False, True, True]
print(data_boolean)

# kumpulan data campuran
data_campuran = [1, 2, 3, 'satu', 'dua', True, False]
print(data_campuran)

## cara alternatif membuat list
data_range = (range(0, 10))
print(data_range)
data_list = list(range(0, 10))
print(data_list)

# membuat list dengan for loop, list comprehension
list_pake_for = [i for i in range(0, 10)]
print(list_pake_for)
data_pangkat = [i**2 for i in range(0, 10)]
print(data_pangkat)

# membuat list pake for pake if
list_pake_for_if = [i for i in range(0, 10) if i != 2]
print(list_pake_for_if)

list_pake_for_if = [i for i in range(0, 10) if i % 2 == 0]
print(list_pake_for_if)

list_pake_for_if = [i**2 for i in range(0, 10) if i % 2 != 0]
print(list_pake_for_if)

