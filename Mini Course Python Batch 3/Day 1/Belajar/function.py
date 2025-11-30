# Fungsi tanpa parameter
# def sapa():
#     print("Selamat pagi")

# # Call a function
# sapa()

# # Fungsi dengan paramater
# def add_number(first_number: int, second_number: int, third_number: int):
#     print((first_number / second_number) + third_number)

# add_number()

# Fungsi dengan return values
def power_number(first_number: int, second_number:int):
    return int(first_number * second_number)

hasil = power_number(5.5, 5)
print(hasil)
print(type(hasil))