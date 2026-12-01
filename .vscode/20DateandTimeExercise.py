# Date and Time (latihan)

import datetime

hari_ini = datetime.date.today()

import datetime as dt

hari_ini = dt.date.today()

print(hari_ini)
print(f"hari ini adalah hari = {hari_ini:%A}")

tanggal = dt.date(2005,10,10)
print(tanggal)
print(f"hari ini adalah hari = {tanggal:%A}")