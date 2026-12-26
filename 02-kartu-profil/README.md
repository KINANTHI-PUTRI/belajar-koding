# Kartu profil

**Bahasa:** HTML dan CSS. **Konsep:** struktur halaman, grid, flexbox, variabel CSS.

Halaman berisi satu kartu nama digital yang tampil rapi di ponsel dan laptop.

## Kode

- [index.html](index.html)

- [style.css](style.css)

## Cara menjalankan

Simpan kedua file dalam satu folder, lalu klik dua kali `index.html`.

## Penjelasan kode

**index.html**

- `<meta name="viewport" ...>` membuat halaman mengikuti lebar layar ponsel. Tanpa baris ini tampilannya mengecil.
- `<link rel="stylesheet" ...>` menghubungkan halaman ke file CSS.
- `<article>` menandai satu isi yang berdiri sendiri. Elemen bermakna seperti ini membantu pembaca layar.
- `aria-hidden="true"` membuat inisial di avatar dilewati pembaca layar, karena namanya sudah ada di `<h1>`.

**style.css**

- `:root { --utama: ... }` menyimpan warna sebagai variabel. Ubah satu baris, seluruh kartu berganti warna.
- `box-sizing: border-box` membuat lebar elemen sudah termasuk padding.
- `display: grid` dengan `place-items: center` menaruh kartu tepat di tengah layar.
- `width: min(320px, 90vw)` berarti lebar 320 piksel, tetapi tidak pernah melebihi 90% layar.
- `border-radius: 50%` pada kotak 88 × 88 menghasilkan lingkaran.
- `display: flex` dengan `gap` menjajarkan daftar keahlian dan memberi jarak antar-item.
- `:focus-visible` memberi tampilan yang sama bagi pengguna yang menekan Tab.

## Kembangkan sendiri

Ganti isinya dengan datamu, tambah mode gelap dengan `@media (prefers-color-scheme: dark)`, lalu terbitkan di GitHub Pages.
