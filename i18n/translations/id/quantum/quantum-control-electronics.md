# Elektronika Kendali Kuantum

> **Domain:** quantum | **Difficulty:** journeyman | **Safety:** green

*Hanya materi referensi. Verifikasi informasi ini dengan sumber primer dan profesional yang berkualifikasi sebelum bertindak. Entri ini bukan satu-satunya sumber informasi.*

## Overview

Qubit superkonduktor dikendalikan dengan pulsa gelombang mikro berbentuk tertentu, dan elektronika kendali yang membuat pulsa tersebut. Entri ini memungkinkan pembaca mengikuti jalur sinyal dari instruksi digital hingga pulsa pada frekuensi qubit, serta menyebutkan tahap yang menjadi bagian dari setiap perangkat keras. Pada 2023 NIST melaporkan fidelitas gerbang satu qubit di atas 99.5 persen, dibatasi oleh koherensi qubit, dengan pulsa kendali dari sirkuit digital superkonduktor.

## Prerequisites

- Gagasan dasar tentang gelombang sinus, amplitudo, dan fasenya.
- Gagasan tentang qubit sebagai sistem kuantum dua tingkat.

## Materials & Tools

Tidak ada. Entri ini menjelaskan prinsip dan tidak memberikan langkah pembuatan, pengkabelan, atau pengoperasian. Instrumen yang disebut dalam Procedure adalah generator bentuk gelombang arbitrer (AWG) dan sumber gelombang mikro yang menyediakan frekuensi pembawa.

## Procedure

1. Mulailah dari instruksi digital. Prosesor host mengirim sinyal digital atau urutan bit ke lapisan kendali dan pengukuran.
2. Ubah sinyal digital menjadi bentuk gelombang kendali. Lapisan kendali dan pengukuran mengubah sinyal digital menjadi sinyal kendali analog atau gelombang.
3. Bangun envelope bentuk gelombang. AWG mendefinisikan bentuk gelombang sebagai titik-titik acuan: target tegangan pada waktu tertentu. AWG melompat di antara titik-titik itu atau melakukan interpolasi.
4. Tambahkan pembawa. Frekuensi maksimum AWG biasanya beberapa gigahertz, sedangkan qubit superkonduktor bekerja pada frekuensi gelombang mikro. Dua gelombang sinus yang berbeda fase 90 derajat, masing-masing dimodulasi amplitudonya dengan data I dan Q lalu dijumlahkan, menghasilkan amplitudo dan fase apa pun pada frekuensi pembawa.
5. Kirim pulsa ke qubit melalui resonator. Pulsa melewati resonator gelombang mikro yang terhubung secara kapasitif dengan qubit. Resonator di-detune terhadap qubit.
6. Terapkan drive selama durasi tertentu. Evolusi alami qubit di bawah drive menjalankan gerbang satu qubit setelah waktu tersebut berlalu.
7. Jaga beberapa kanal tetap selaras. AWG multikanal dapat menjalankan kanal-kanalnya dengan offset fase yang dikendalikan secara presisi.
8. Baca qubit melalui pengukuran kuantum. Entri ini tidak menjelaskan cara perangkat keras pembacaan dibangun.
9. Periksa keluaran. AWG dapat memberi daya pada perangkat yang diuji dan menganalisis hasilnya untuk memastikan operasi yang benar atau menemukan kesalahan. Gunakan pemeriksaan yang sama pada rangkaian kendali: jika keluaran yang terukur tidak sesuai dengan bentuk gelombang yang dimaksud, hentikan dan cari kesalahannya sebelum menjalankan qubit.

## Safety Notes

- Tahap kriogenik: qubit superkonduktor didinginkan jauh di bawah suhu ruang. Program NIST menjelaskan qubit yang dipasang pada tahap 10 mK. Hanya staf terlatih yang mengoperasikan kriostat, sesuai prosedur pabrikan.
- Perangkat keras kendali gelombang mikro: entri ini tidak memberikan langkah pengkabelan, pemberian daya, atau pengoperasian. Jangan membangun atau memberi daya elektronika kendali berdasarkan entri ini.
- Kompetensi: pekerjaan pada perangkat keras kriogenik atau gelombang mikro memerlukan pelatihan dan pengawasan yang tidak diberikan oleh entri ini.

## Verification

- **Status:** draft
- **Tested by:** —
- **Date:** —

## Sources

- Superconducting quantum computing (CC-BY-SA-4.0, en)
- Arbitrary waveform generator (CC-BY-SA-4.0, en)
- In-phase and quadrature components (CC-BY-SA-4.0, en)
- Quantencomputer (CC-BY-SA-4.0, de)
- Flux Quantum Electronics (public-domain, en)
