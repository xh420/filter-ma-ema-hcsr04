import csv
import os
import time
import serial

PORT = "COM3"   # ganti sesuai port di Arduino IDE (Tools, Port)
JUMLAH = 500    # harus sama dengan JUMLAH di program ESP32
FOLDER = os.path.dirname(os.path.abspath(__file__))   # folder tempat skrip ini berada

ser = serial.Serial(PORT, 115200, timeout=2)
time.sleep(2)   # ESP32 biasanya menyala ulang saat port dibuka

while True:
    nama = input("Nama file tanpa .csv (kosongkan untuk selesai): ").strip()
    if nama == "":
        break

    jalur = os.path.join(FOLDER, nama + ".csv")
    ser.reset_input_buffer()
    ser.write(b"r\n")   # perintah mulai untuk ESP32

    with open(jalur, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "waktu_ms", "jarak_cm"])
        tersimpan = 0
        kosong = 0
        while tersimpan < JUMLAH:
            baris = ser.readline().decode(errors="ignore").strip()
            if baris == "":
                kosong += 1
                if kosong >= 5:
                    print("Tidak ada data selama 10 detik. Cek port, kabel, dan program ESP32.")
                    break
                continue
            kosong = 0
            bagian = baris.split(",")
            if len(bagian) != 3:
                continue
            try:
                n, t, j = int(bagian[0]), int(bagian[1]), float(bagian[2])
            except ValueError:
                continue
            w.writerow([n, t, j])
            tersimpan += 1
            if tersimpan % 100 == 0:
                print(tersimpan, "dari", JUMLAH)
    print("tersimpan di:", jalur, "(", tersimpan, "bacaan )")

ser.close()