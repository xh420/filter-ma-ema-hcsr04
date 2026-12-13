# Filter MA vs EMA untuk Reduksi Noise HC-SR04

Analisis perbandingan filter FIR (Moving Average) dan IIR (Exponential Moving Average) untuk reduksi noise pada data jarak sensor ultrasonik HC-SR04. Filtering dan evaluasi dilakukan di domain frekuensi.

Tugas UAS mata kuliah Pengolahan Sinyal Digital, kelas 2025E.

## Anggota
- Hafizh Akmalian Putra Pambudi (25031554104)
- Revaldo Meisya Nadin Rifai (25031554064)
- Mario Zaqy Astamar Putra (25031554179)

## Isi repository
| File / folder | Isi |
|---|---|
| `filter-ma-ema-hcsr04-ESP32.ino` | Program ESP32: membaca HC-SR04 dan mengirim 500 bacaan lewat serial |
| `data-extract.py` | Skrip Python: menerima data serial dari ESP32 dan menyimpannya ke CSV |
| `PSD_data/` | 18 file CSV hasil rekaman |
| `Proyek_UAS_PSD_FIR_IIR_HC_SR04.ipynb` | Notebook Google Colab: analisis lengkap |

## Rangkaian
| Pin HC-SR04 | Pin ESP32 |
|---|---|
| VCC | 5V (VIN) |
| GND | GND |
| TRIG | GPIO 27 |
| ECHO | GPIO 26 |

ESP32 dihubungkan ke laptop dengan kabel USB.

## Cara kerja program ESP32
- Menunggu perintah dari serial (huruf apa saja + Enter), lalu merekam 500 bacaan.
- Satu bacaan tiap 100 ms (fs = 10 Hz), dijadwalkan dengan `millis()` supaya jedanya tetap.
- Jarak = durasi pantulan (µs) / 57,13, dengan batas tunggu 30 ms. Jika tidak ada pantulan, nilainya 0.
- Format keluaran per baris: `n,waktu_ms,jarak_cm`.

## Cara merekam data
1. **Upload program ESP32**
   - Buka `filter-ma-ema-hcsr04-ESP32.ino` di Arduino IDE.
   - Pilih board ESP32 di *Tools > Board*, dan port di *Tools > Port* (misalnya COM3).
   - Klik Upload.
   - **Tutup Serial Monitor**, karena port tidak bisa dipakai dua program sekaligus.
2. **Siapkan Python**
   ```
   pip install pyserial
   ```
3. **Sesuaikan port** di `data-extract.py`:
   ```python
   PORT = "COM3"   # samakan dengan port di Arduino IDE
   JUMLAH = 500    # harus sama dengan JUMLAH di program ESP32
   ```
4. **Jalankan skrip**
   ```
   python data-extract.py
   ```
5. **Ketik nama file** (tanpa .csv), lalu Enter. Skrip mengirim perintah mulai ke ESP32 dan menyimpan 500 bacaan (sekitar 50 detik) di folder yang sama dengan skrip. Ulangi untuk rekaman berikutnya. Kosongkan nama lalu Enter untuk selesai.

Nama file harus mengikuti format ini supaya terbaca notebook:
- Statis: `statis_<jarak>cm_<kondisi>`, contoh `statis_20cm_K0`
- Tangga: `tangga_<kondisi>_<nomor>`, contoh `tangga_K1_3`

K0 = tanpa gangguan, K1 = dengan gangguan kipas.

## Cara menjalankan notebook
1. Upload semua CSV ke Google Drive, folder `MyDrive/PSD_data/`.
2. Buka `Proyek_UAS_PSD_FIR_IIR_HC_SR04.ipynb` di Google Colab.
3. Klik *Runtime > Run all*, lalu izinkan akses Google Drive.

## Metode singkat
1. Cek kualitas dan sampling data
2. Spektrum daya (FFT, normalisasi Parseval) dan uji noise putih Bartlett
3. Desain filter: MA dengan N = 5, 10, 20 dan EMA dengan α = 2/(N+1)
4. Filtering di domain frekuensi: Y(f) = H(f) · X(f)
5. Evaluasi: SNR improvement dan daya di atas 1 Hz (data statis), SER (data tangga)

## Hasil utama (N = 10, K0)
| Metrik | MA | EMA |
|---|---|---|
| SNR improvement | 6,99 dB | 7,06 dB |
| Daya tersisa di atas 1 Hz | 1,27% | 2,58% |
| SER tangga | 14,41 dB | 15,91 dB |

MA dan EMA sama kuat membuang noise. MA lebih banyak membuang noise di atas 1 Hz, sedangkan EMA lebih baik menjaga bentuk perpindahan. Gangguan kipas menambah drift dan lonjakan di frekuensi rendah, sehingga kedua filter kurang efektif.
