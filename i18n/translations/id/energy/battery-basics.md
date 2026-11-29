# Dasar-Dasar Baterai

> **Domain:** energy | **Difficulty:** journeyman | **Safety:** red

*Hanya materi referensi. Verifikasi informasi ini pada sumber primer dan
tenaga profesional yang berkualifikasi sebelum bertindak berdasarkannya. Entri
ini bukan satu-satunya sumber informasi.*

## Ikhtisar

Baterai menyimpan energi listrik secara kimiawi. Baterai timbal-asam adalah
kimia yang paling mudah diisi ulang; ion litium lebih rapat tetapi lebih
sulit dibuat dari nol.

## Prasyarat

- [Peleburan Logam](../../../../domains/materials/metal-smelting.md)
- [Kimia](../../../../domains/materials/chemistry.md)

## Bahan & Alat

- Pelat timbal (kisi + material aktif)
- Asam sulfat (30% H₂SO₄)
- Selubung (plastik atau karet keras)
- Separator (karet berpori, anyaman kaca)
- Terminal

## Prosedur

### Sel Timbal-Asam (2 V per sel)

1. Cetak grid timbal; olesi dengan timbal oksida (positif) dan timbal spons
   (negatif).
2. Susun plat berselang-seling dengan separator.
3. Las strap ke terminal.
4. Isi dengan asam sulfat 30%.
5. **Pengisian formasi:** pengisian lambat selama 24 jam untuk mengubah pasta.

### 6 Sel = Baterai 12 V

- 6 sel seri → 12 V nominal.
- Kapasitas: Ah = luas plat x jumlah plat.

### Pengisian

1. **Bulk:** arus konstan hingga 14.4 V.
2. **Absorpsi:** tegangan konstan 14.4 V sampai arus turun menjadi 3% dari
   kapasitas.
3. **Float:** 13.6 V untuk mempertahankan.

### Perawatan

- Isi dengan air suling setiap bulan.
- Setimbangkan setiap 1–3 bulan (15.5 V selama 2 jam).
- Jangan pernah mengosongkan baterai di bawah 50% (12.1 V).
- Jaga terminal tetap bersih; lumasi dengan gemuk.

### Kimia Lainnya

- **NiFe (Edison):** 1.2 V/sel; hampir tidak bisa dihancurkan; efisiensi
  rendah.
- **NiCd:** 1.2 V/sel; kadmium beracun.
- **LiFePO₄:** 3.2 V/sel; aman; memerlukan BMS.

## Catatan Keselamatan

- **Bahaya merah:** Asam sulfat membakar. Timbal bersifat neurotoksik. Pakai
  sarung tangan, kacamata pengaman, dan apron. Kerjakan di ruang terbuka.
- **Hidrogen eksplosif** selama pengisian — ventilasi.
- Jangan pernah membuat hubungan singkat pada terminal; jangan pernah membalik polaritas.
- Buang timbal dan asam dengan benar.

## Verifikasi

- **Status:** draft
- **Tanggal:** 2026-05-01

## Sumber

- US DOE Battery Handbook (domain publik)
- US Army Battery Manual (domain publik)
