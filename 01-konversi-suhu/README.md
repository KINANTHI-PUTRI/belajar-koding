# Konversi suhu

**Bahasa:** Python. **Konsep:** input, fungsi, percabangan, penanganan error.

Program bertanya suhu dalam Celsius lalu mengubahnya ke Fahrenheit, Kelvin, atau Reamur.

## Kode

- [suhu.py](suhu.py)

## Cara menjalankan

```bash
python suhu.py
```

Masukkan `30` lalu `F`. Hasilnya `30.0°C = 86.00 °F`.

## Penjelasan kode

- `def celsius_ke(nilai, tujuan)` membuat fungsi. Rumus dipisah dari tanya jawab supaya bisa dipakai ulang dan diuji.
- `if tujuan == "F"` memilih rumus. Setelah `return`, fungsi langsung selesai, jadi tidak perlu `else`.
- `raise ValueError(...)` memberi tahu pemanggil bahwa tujuannya tidak dikenal.
- `float(input(...))` mengubah teks menjadi angka desimal. Teks seperti `abc` memicu `ValueError`.
- `.strip().upper()` membuang spasi dan membesarkan huruf, sehingga ` f ` tetap dikenali sebagai `F`.
- `try ... except` menangkap kedua kesalahan tadi di satu tempat, jadi program tidak berhenti dengan pesan merah.
- `satuan` memakai `K` tanpa tanda derajat, karena Kelvin memang tidak ditulis dengan derajat.
- `{hasil:.2f}` menampilkan dua angka di belakang koma.
- `if __name__ == "__main__"` menjalankan `main()` hanya saat file dijalankan langsung, bukan saat di-import.

## Kembangkan sendiri

Izinkan suhu asal selain Celsius, dan ulangi pertanyaan sampai input benar.
