# episode latihan logika dan komparasi

# membuat gabungan area rentang dari angka

# ++++++3-----------10+++++++

inputuser = float(input("Masukkan angka yang bernilai\nkurang dari 3\natau\nlebih dari 10: "))

# ++++++3--------------------
# memeriksa angka kurang dari 3
iskurangdari = (inputuser < 3)
print('kurang dari 3:', iskurangdari)

# --------------------10++++++
# memeriksa angka lebih dari 10
islebihdari = (inputuser > 10)
print('lebih dari 10:', islebihdari)

# ++++++3-----------10+++++++

iscorrect = iskurangdari or islebihdari
print('angka yang anda masukkan:', iscorrect)


# ------3+++++++++++10-------
# Kasus irisan
print("\n",10*"=","\n")
inputuser = float(input("Masukkan angka yang bernilai\nlebih dari 3\natau\nkurang dari 10: "))

# ------3+++++++++++10
# memeriksa angka lebih dari 3
islebihdari = (inputuser > 3)
print('lebih dari 3:', islebihdari)

# 3+++++++++++10------
# memeriksa angka kurang dari 10
iskurangdari = (inputuser < 10)
print('kurang dari 10:', iskurangdari)

# ------3+++++++++++10-------
iscorrect = islebihdari and iskurangdari
print('angka yang anda masukkan:', iscorrect)