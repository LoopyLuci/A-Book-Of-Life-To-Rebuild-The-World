# Mitigasi Kesalahan Kuantum

> **Domain:** quantum | **Difficulty:** master | **Safety:** green

*Hanya materi referensi. Verifikasi informasi ini dengan sumber primer dan profesional yang berkualifikasi sebelum bertindak. Entri ini bukan satu-satunya sumber informasi.*

## Overview

Mitigasi kesalahan mengurangi pengaruh derau terhadap hasil sirkuit kuantum yang berderau. Mitigasi menjalankan sekumpulan sirkuit dan menerapkan pascapemrosesan pada data yang diukur. Mitigasi tidak memperbaiki kesalahan selama proses berjalan, seperti yang dilakukan koreksi kesalahan kuantum, sehingga hanya dapat memanfaatkan hasil dari sirkuit yang berderau. Pembaca akan mampu menyebutkan metode mitigasi utama, menyatakan asumsi setiap metode, dan menyatakan biaya setiap metode dalam pengukuran tambahan.

## Prerequisites

- Entri tentang koreksi kesalahan kuantum, atau pemahaman praktis tentangnya.
- Gagasan praktis tentang nilai ekspektasi dan tentang algoritma variasional, seperti variational quantum eigensolver.
- Pelatihan dalam komputasi kuantum dan statistik untuk data hasil pengambilan sampel. Entri ini tidak menyediakan pelatihan tersebut.

## Materials & Tools

Tidak ada. Entri ini menjelaskan metode dan tidak memberikan langkah perangkat lunak, perangkat keras, atau pengoperasian. Bagian yang digunakan metode-metode ini adalah:

- Prosesor kuantum berderau, jenis yang oleh artikel NISQ disebut perangkat NISQ.
- Prosesor klasik, untuk pascapemrosesan dan untuk optimiser.
- Sekumpulan sirkuit, yang dijalankan sebagai pengganti satu sirkuit tunggal.

## Procedure

1. Pilih sirkuit yang keluarannya berupa nilai ekspektasi. Dalam algoritma variasional, prosesor kuantum menghitung nilai ekspektasi sistem terhadap sebuah observabel, sering kali Hamiltonian, dan optimiser klasik memperbaiki tebakan tersebut.
2. Jalankan sekumpulan sirkuit, bukan satu. Metode mengurangi pengaruh derau dengan menjalankan kumpulan itu dan melakukan pascapemrosesan pada data yang diukur.
3. Pilih metode. Artikel NISQ menyebutkan tiga: ekstrapolasi derau-nol, verifikasi simetri, dan pembatalan kesalahan probabilistik.
4. Untuk ekstrapolasi derau-nol, perkuat derau sirkuit secara sengaja dan ekstrapolasi hasilnya kembali ke batas derau-nol. Metode ini mengasumsikan kesalahan berskala secara dapat diprediksi terhadap tingkat derau. Cocokkan fungsi polinomial atau eksponensial pada data yang berderau untuk menyimpulkan hasil bebas derau.
5. Untuk verifikasi simetri, periksa setiap hasil yang diukur terhadap hukum kekekalan sistem, seperti jumlah partikel atau spin dalam soal kimia. Buang hasil yang melanggar simetri, atau koreksi dengan pascaseleksi.
6. Untuk pembatalan kesalahan probabilistik, tuliskan operasi ideal sebagai kombinasi linear dari operasi berderau yang dapat dijalankan pada perangkat keras. Beban pengambilan sampel biasanya tumbuh secara eksponensial terhadap laju kesalahan.
7. Rencanakan biayanya. Mitigasi membutuhkan lebih banyak pengukuran daripada sirkuit yang tidak dimitigasi. Varian ekstrapolasi derau-nol yang dibantu kemurnian mencapai tingkat kesalahan yang lebih tinggi, di mana ekstrapolasi konvensional gagal, dengan biaya pengukuran tambahan.

Sumber yang dibaca untuk entri ini tidak memberikan angka beban untuk metode apa pun, sehingga tidak ada angka yang diberikan di sini. Pembaca sebaiknya mengambil angka tersebut dari sumber primer.

## Safety Notes

- Tidak ada bahaya fisik yang dijelaskan dalam entri ini. Bahayanya adalah hasil yang salah. Nilai yang dimitigasi dapat tampak lebih presisi daripada sebenarnya, dan setiap metode hanya berlaku dalam asumsinya.
- Pembatalan kesalahan probabilistik hanya cocok untuk sirkuit dengan derau yang relatif rendah, karena beban pengambilan sampelnya tumbuh secara eksponensial terhadap laju kesalahan.
- Pemilihan metode harus disesuaikan dengan soal dan perangkat kerasnya. Periksa hasilnya terhadap sumber primer sebelum mengandalkannya.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Noisy intermediate-scale quantum computing (CC-BY-SA-4.0, en)
- Quantum error correction (CC-BY-SA-4.0, en)
- Quantenfehlerkorrektur (CC-BY-SA-4.0, de)
- Variational quantum eigensolver (CC-BY-SA-4.0, en)
