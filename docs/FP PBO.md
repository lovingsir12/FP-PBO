PROPOSAL PROYEK KECIL 

PEMROGRAMAN BERORIENTASI OBJEK

Gem Match

Pemula

Jonathan Anderson Manurung	5054241014

DEPARTEMEN TEKNIK INFORMATIKA  
FAKULTAS TEKNOLOGI INFORMASI DAN KOMUNIKASI  
INSTITUT TEKNOLOGI SEPULUH NOPEMBER  
2025

1. Latar Belakang Permainan

Di era digital yang serba cepat, tingkat stres di kalangan mahasiswa dan pekerja kantoran semakin meningkat. Banyak orang mencari hiburan singkat (*micro-breaks*) di sela-sela kesibukan mereka untuk menyegarkan pikiran. Namun, banyak *game* modern saat ini terlalu kompleks, membutuhkan waktu lama untuk dipelajari, atau memerlukan perangkat spesifikasi tinggi.

"Gem Match\!" hadir sebagai solusi berupa *game* bergenre *Match-3 Puzzle* yang ringan, intuitif, dan dapat dimainkan dalam sesi singkat. Permainan ini tidak hanya berfungsi sebagai sarana hiburan (*stress relief*), tetapi juga melatih kemampuan pengenalan pola (*pattern recognition*) dan pengambilan keputusan cepat di bawah tekanan waktu atau batasan langkah.

2. Deskripsi Permainan

**Tujuan:** Pemain bertujuan untuk mengumpulkan poin sebanyak-banyaknya dan menyelesaikan target level dengan menukar posisi permata (*gem*) untuk mencocokkan minimal tiga permata berwarna sama.

**User Story:**

* "Sebagai pemain, saya ingin dapat menukar dua permata yang bersebelahan agar terbentuk barisan tiga permata atau lebih yang sama."  
* "Sebagai pemain, saya ingin melihat permata yang cocok meledak dan menghilang, lalu digantikan oleh permata baru yang jatuh dari atas."  
* "Sebagai pemain, saya ingin mendapatkan skor tambahan jika berhasil membuat reaksi berantai (*combo*)."  
* "Sebagai pemain, saya ingin menghadapi tantangan berupa batas langkah (*moves*) atau batas waktu untuk menyelesaikan level."  
    
3. Manfaat Permainan

**Manfaat bagi Komunitas/Masyarakat:**

* **Kognitif:** Melatih ketelitian mata dan kecepatan berpikir taktis dalam memecahkan *puzzle*.  
* **Psikologis:** Memberikan rasa kepuasan instan (*instant gratification*) melalui visual dan audio efek saat permata pecah, yang efektif meredakan stres ringan.

**Nilai Komersial:**

* Genre *Match-3* adalah salah satu genre paling *profitable* di industri *mobile game* (seperti Candy Crush).  
* Potensi monetisasi di masa depan melalui model *Freemium*: Gratis dimainkan, namun menjual item bantuan (*power-ups*) atau nyawa tambahan (*lives*).  
* Integrasi iklan (Ads) di antara pergantian level.  
    
4. Fitur-fitur Permainan 

**Skenario Utama:** Pemain dihadapkan pada papan (Grid 8x8). Pemain memilih satu permata dan menggesernya ke atas/bawah/kiri/kanan. Jika perpindahan menghasilkan deretan 3+ warna sama, permata hancur dan skor bertambah. Jika tidak, permata kembali ke posisi semula.

**Fitur Utama:**

1. **Mekanisme Swap & Match:** Logika inti pertukaran objek dan validasi kecocokan (horizontal/vertikal).  
2. **Gravity System:** Permata di atas akan jatuh mengisi ruang kosong setelah pencocokan.  
3. **Scoring & Combo:** Perhitungan skor eksponensial untuk *combo* beruntun.  
4. **Level Objectives:** Target skor atau target menghancurkan warna tertentu.  
5. **GUI Interaktif:** Tampilan visual menggunakan pustaka grafis (misalnya JavaFX atau Swing) yang responsif.  
     
5. Fitur Kecerdasan Artifisial (Opsional)

**Fitur: Auto-Hint System** Saya akan mengimplementasikan algoritma pencarian sederhana (Heuristik) untuk fitur "Petunjuk".

* **Cara Kerja:** Jika pemain tidak melakukan input selama 5 detik, sistem akan memindai *grid* (papan permainan) untuk mencari kemungkinan langkah yang valid (potensi *match-3*).  
* **Output:** Salah satu permata yang bisa ditukar akan bersinar atau berkedip untuk memberi tahu pemain langkah yang tersedia.

6. Cakupan Permainan

**Target Semester (Wajib Selesai):**

* Implementasi *Core Gameplay Loop* (Swap, Match, Clear, Refill).  
* Sistem Skor dasar.  
* Satu level yang dapat dimainkan tanpa *bug* (Infinite mode).  
* UI dasar (Menu Utama, Papan Permainan, Game Over).

**Target Lomba (Pengembangan Lanjut):**

* Implementasi *Special Gems* (Bom area, *Color Bomb*) menggunakan konsep *Inheritance* yang lebih kompleks.  
* Sistem *Save/Load* progres pemain.  
* Animasi transisi yang halus dan *Sound Effects*.  
* Leaderboard lokal.  
    
7. Desain Kelas (Class Diagram)

Proyek ini akan menerapkan prinsip OOP secara ketat:

* **Encapsulation:** Semua atribut pernata dan papan bersifat private/protected.  
* **Inheritance:** SpecialGem mewarisi sifat Gem.  
* **Polymorphism:** Metode destroy() akan memiliki perilaku berbeda pada NormalGem (hanya hilang) dan BombGem (meledak area 3x3).

**Identifikasi Kelas Utama:**

1. GameEngine: Mengatur *state* permainan (Start, Playing, Pause, Game Over).  
2. Board: Merepresentasikan *grid* 2D, menangani logika jatuhnya permata.  
3. Gem (Abstract Class): Kelas induk untuk semua tipe permata. Memiliki atribut color, x, y.  
4. NormalGem & SpecialGem: Turunan dari kelas Gem.  
5. Player: Menyimpan data nama dan skor tertinggi.  
6. InputHandler: Menangani *event* klik *mouse* dari pengguna.  
 


8. Pembagian Kerja Tim

Mengingat proyek ini dikerjakan secara individu, seluruh tanggung jawab pengembangan akan ditangani oleh satu orang dengan pembagian peran berdasarkan fase pengerjaan sebagai berikut:

| Peran yang Dijalankan | Fokus Tanggung Jawab |
| :---- | :---- |
| **Backend Engineer** | Mengimplementasikan logika inti permainan (OOP Core), algoritma pencocokan *match-3*, dan struktur data papan permainan. |
| **UI/UX Designer** | Merancang antarmuka grafis (GUI), menangani *event listener* (input mouse/keyboard), serta integrasi aset visual. |
| **System Tester** | Melakukan *debugging*, memastikan tidak ada *glitch* pada logika jatuh/gravitasi permata, dan menyusun laporan akhir. |

9. Kompetisi yang akan Diikuti

**Nama Kompetisi:** GEMASTIK (Pagelaran Mahasiswa Nasional Bidang Teknologi Informasi dan Komunikasi) **Divisi:** Pengembangan Perangkat Lunak atau Pengembangan Game (Game Development). **Penyelenggara:** Pusat Prestasi Nasional (Puspresnas) Kemendikbudristek.

**Kesesuaian:** Gemastik adalah kompetisi TIK paling bergengsi bagi mahasiswa Indonesia. Kategori *Game Development* sangat sesuai dengan proyek "Gem Match\!". Kami akan menekankan pada aspek algoritma efisien dalam pencocokan pola dan kebersihan kode (*clean code*) sesuai prinsip OOP yang diajarkan di kelas. Target teknologi adalah Java (Desktop) atau C\# (jika menggunakan Unity), yang sesuai dengan kurikulum.