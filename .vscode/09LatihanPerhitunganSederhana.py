# Latihan konversi satuan temperature

# program konversi celcius ke satuan lain

print("\nProgram Konversi Satuan Temperature\n")

celcius = float(input("Masukkan suhu dalam Celcius: "))
print("Suhu dalam Celcius: ", celcius, "C")

# konversi ke reamur
reamur = (4/5) * celcius
print("Suhu dalam Reamur: ", reamur, "R")

# konversi ke fahrenheit
fahrenheit = (9/5) * celcius + 32
print("Suhu dalam Fahrenheit: ", fahrenheit, "F")

# konversi ke kelvin
kelvin = celcius + 273
print("Suhu dalam Kelvin: ", kelvin, "K")