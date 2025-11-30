# Percabangan digunakan untuk membuat keputusan

# Contoh if sederhana
nilai = 80

if nilai > 70:
    print("Selamat kamu lulus")

# # If - else
# umur = 15

# if umur >= 17:
#     print("Kamu sudah dewasa dan punya KTP")
# else:
#     print("Maaf kamu belom dewasa")

# Contoh if - elif - else
nilai_siswa = 30

if nilai_siswa >= 90:
    print(nilai_siswa, "Nilai kamu A, pertahankan")
elif nilai_siswa >= 80:
    print("Nilai kamu B")
elif nilai_siswa >= 60:
    print("Nilai kamu C")
else:
    print("Belajar lagi ya")