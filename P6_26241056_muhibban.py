# 1. Meminta input dua digit terakhir NIM secara terpisah dan konversi ke int
a = int(input("Digit A: "))
b = int(input("Digit B: "))

# 2. Membuat dua kondisi Boolean berdasarkan batas nilai >= 5
kondisi1 = a >= 5
kondisi2 = b >= 5

# 3. Menampilkan nilai evaluasi dari kondisi1 dan kondisi2 (True/False)
print(f"Kondisi 1: {kondisi1}")
print(f"Kondisi 2: {kondisi2}")

# 4. Melakukan dan menampilkan hasil 4 operasi logika (NOT, AND, OR, XOR)
hasil_not = not kondisi1
hasil_and = kondisi1 and kondisi2
    
hasil_or = kondisi1 or kondisi2
hasil_xor = kondisi1 ^ kondisi2

print(f"NOT: {hasil_not}")
print(f"AND: {hasil_and}")
print(f"OR: {hasil_or}")
print(f"XOR: {hasil_xor}")

# 5. Penjelasan perbedaan OR dan XOR saat kedua kondisi bernilai True:
# Operator OR (Inclusive OR) bernilai True jika minimal satu atau kedua kondisi
# bernilai True, sedangkan XOR (Exclusive OR) hanya bernilai True jika kedua
# kondisi memiliki nilai yang berbeda (satu True dan satu False), sehingga
# ketika keduanya True, XOR menghasilkan False.