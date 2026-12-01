# Kita belajar Casting
# Casting adalah mengubah dari satu tipe data ke tipe data lain
# tipe data = int, float, str, bool

## INTEGER
print("====INTEGER====")
data_int = 0;
print("data = ", data_int, "type =", type(data_int))

data_float = float(data_int)
print("data = ", data_float, "type =", type(data_float))

data_str = str(data_int)
print("data = ", data_str, "type =", type(data_str))

data_bool = bool(data_int) # akan false jika nilai int = 0
print("data = ", data_bool, "type =", type(data_bool))

## FLOAT
print("====FLOAT====")
data_float = 9.9;
print("data = ", data_float, "type =", type(data_float))

data_int = int(data_float) # akan dibulatkan ke bawah, tidak dibulatkan ke atas
data_str = str(data_float)
data_bool = bool(data_float) # akan false jika nilai float = 0.0
print("data = ", data_int, "type =", type(data_int))
print("data = ", data_str, "type =", type(data_str))
print("data = ", data_bool, "type =", type(data_bool))

## BOOLEAN
print("====BOOLEAN====")
data_bool = False;
print("data = ", data_bool, ",type =", type(data_bool))

data_int = int(data_bool) # akan dibulatkan ke bawah, tidak dibulatkan ke atas
data_str = str(data_bool)
data_float = float(data_bool)
print("data = ", data_int, "type =", type(data_int))
print("data = ", data_str, "type =", type(data_str))
print("data = ", data_float, "type =", type(data_float))

## STRING
print("====STRING====")
data_str = "";
print("data = ", data_str, ",type =", type(data_str))

data_int = int(data_str) # harus berupa angka yang ditulis dalam string, jika tidak akan error
data_float = float(data_str) # harus berupa angka yang ditulis dalam string, jika tidak akan error
data_bool = bool(data_str) # false jika string kosong, true jika string tidak kosong
print("data = ", data_int, "type =", type(data_int))
print("data = ", data_float, "type =", type(data_float))
print("data = ", data_bool, "type =", type(data_bool))