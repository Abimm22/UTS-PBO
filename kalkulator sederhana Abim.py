import json

class Calculator:
    def __init__(self):
        self.history = []  

    def hitung(self, operasi, a, b):
        if operasi == "+":
            hasil = a + b
        elif operasi == "-":
            hasil = a - b
        elif operasi == "*":
            hasil = a * b
        elif operasi == "/":
            hasil = a / b
        else:
            return "Operasi tidak valid!"

        # Representasi string menggunakan f-string 
        teks_hasil = f"{a} {operasi} {b} = {hasil}"
        print(teks_hasil)

        # Simpan ke history
        self.history.append(teks_hasil)
        return hasil

    def save_history(self, filename="hasil.json"):
        # Serialisasi ke JSON
        with open(filename, "w") as f:
            json.dump(self.history, f, indent=4)
        print(f"Riwayat berhasil disimpan ke {filename}")


# kalkulator sederhana
calc = Calculator()

print(" KALKULATOR SEDERHANA ")
a = float(input("Masukkan angka pertama: "))
operasi = input("Masukkan operasi (+, -, *, /): ")
b = float(input("Masukkan angka kedua: "))

calc.hitung(operasi, a, b)

# menyimpan hasil ke file JSON
calc.save_history()