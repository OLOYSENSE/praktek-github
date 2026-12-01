## konversi dari Fahrenheit ke Kelvin
print('===FAHRENHEIT - KELVIN===')

Fahrenheit = float(input('masukkan angka suhu dalam Fahrenheit: '))

# jadikan ke celcius dahulu
celcius = (5 / 9) * (Fahrenheit-32)
print('suhu dalam Kelvin =', celcius + 273, 'K')

## konversi dari Kelvin ke Fahrenheit
print('===KELVIN - FAHRENHEIT===')

Kelvin = float(input('masukkan angka suhu dalam Kelvin: '))

# jadikan ke celcius dahulu
celcius = Kelvin - 273
print('suhu dalam Fahrenheit =', (9 / 5) * celcius + 32, 'F')