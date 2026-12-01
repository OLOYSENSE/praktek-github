# masukan angka

# -------0+++++++++++++5--------8+++++++++++++11--------------
inputuser = float(input("Masukkan angka yang bernilai\nlebih dari 0\natau\nkurang dari 5 dan lebih dari 8\natau\nkurang dari 11: "))

islebihdari0 = (inputuser > 0)
print('lebih dari 0:', islebihdari0)
iskurangdari5 = (inputuser < 5)
print('kurang dari 5:', iskurangdari5)
islebihdari8 = (inputuser > 8)
print('lebih dari 8:', islebihdari8)
iskurangdari11 = (inputuser < 11)
print('kurang dari 11:', iskurangdari11)

iscorrect = islebihdari0 or iskurangdari5 and islebihdari8 or iskurangdari11
print('angka yang anda masukkan:', iscorrect)


# +++++++0-------------5++++++++8-------------11++++++++++++++
print("\n",10*"=","\n")
inputuser = float(input("Masukkan angka yang bernilai\nkurang dari 0\natau\nlebih dari 5 dan kurang dari 8\natau\nlebih dari 11: "))

iskurangdari0 = (inputuser < 0)
print('kurang dari 0:', iskurangdari0)
islebihdari5 = (inputuser > 5)
print('lebih dari 5:', islebihdari5)
iskurangdari8 = (inputuser < 8)
print('kurang dari 8:', iskurangdari8)
islebihdari11 = (inputuser > 11)
print('lebih dari 11:', islebihdari11)

iscorrect = iskurangdari0 or islebihdari5 and iskurangdari8 or islebihdari11
print('angka yang anda masukkan:', iscorrect)
