# While loop akan terus berjalan selama kondisinya True

# Contoh
# angka = 10
# while angka <= 20:
#     print("Kamu adalah angka ke-", angka)
#     angka = angka + 1

# Cek angka ganjil atau genap
cek_angka = 1

while cek_angka <= 30:
    if cek_angka % 2 == 0:
        print(cek_angka, "Kamu adalah angka genap")
    else:
        print(cek_angka, "Kamu adalah angka ganjil")
    cek_angka = cek_angka + 1