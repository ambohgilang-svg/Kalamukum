# 🕌 Chatbot Ustadz Mufasir - Asisten Pembelajaran Maharah Qira'ah

Proyek ini merupakan tugas Ujian Akhir Semester (UAS) untuk mata kuliah Kecerdasan Buatan (AI) pada Program Studi Pendidikan Bahasa Arab. Chatbot ini dirancang untuk bertindak sebagai tutor virtual yang interaktif guna membantu mahasiswa meningkatkan kemampuan membaca dan memahami teks Arab (*turots*) tingkat menengah.

---

## 👤 Identitas Mahasiswa
* **Nama** : [Isi Nama Kamu]
* **NIM**  : [Isi NIM Kamu]
* **Kelas** : [Isi Kelas/Semester, contoh: PBA - Semester 6][cite: 1]

---

## 📚 Spesifikasi Chatbot
* **Nama Persona** : Ustadz Mufasir
* **Fokus Maharah** : Maharah Qira'ah (Membaca & Memahami Teks Kitab Arab)
* **Target Pengguna**: Tingkat Menengah (*Intermediate*)

### 💡 Alasan Pemilihan Persona & Level
Pada tingkat menengah (*intermediate*), mahasiswa Pendidikan Bahasa Arab mulai dituntut untuk mampu membaca dan menggali hukum atau makna langsung dari kitab-kitab berbahasa Arab klasik maupun kontemporer (kitab gundul/turots). 

Persona **Ustadz Mufasir** dipilih karena mencerminkan seorang guru yang bijaksana, sabar, akademis, dan mengayomi. Alih-alih memberikan terjemahan instan, Ustadz Mufasir menggunakan pendekatan pedagogis yang membimbing mahasiswa secara bertahap agar mampu menganalisis struktur kalimat (*tarkib*), kedudukan kata (*i'rab*), serta memahami esensi kandungan teks secara mandiri[cite: 1].

---

## 🛠️ Layanan API & Library yang Digunakan
1. **Groq API (Model: Llama3-8b-8192)**: Digunakan sebagai mesin kecerdasan buatan (LLM) utama karena memiliki kecepatan pemrosesan respons yang sangat cepat dan akurat dalam memahami konteks kebahasaan[cite: 1].
2. **python-dotenv**: Untuk membaca API key secara aman dari file lingkungan lokal (`.env`) sehingga tidak bocor ke publik[cite: 1].
3. **Rich**: Library Python untuk menghasilkan antarmuka teks terminal yang menarik, berwarna, menggunakan panel, serta memiliki *loading spinner* interaktif[cite: 1].

---

## ✨ Fitur-Fitur Utama
Sesuai dengan ketentuan minimum pada panduan tugas, chatbot ini dilengkapi dengan[cite: 1]:
* **Pesan Pembuka (Greeting) Kontekstual**: Menyambut mahasiswa dengan salam khas islami dan bahasa yang santun sesuai personalitas seorang ustadz[cite: 1].
* **Riwayat Percakapan (Conversation History)**: Chatbot mengingat jalannya percakapan dalam satu sesi sehingga penjelasan materi tetap berkesinambungan[cite: 1].
* **3 Mode Pembelajaran Khusus**:
  1. *📖 Bedah Kitab Turots*: Membantu membaca, menerjemahkan, dan mengoreksi pemahaman potongan teks kitab.
  2. *✍️ Analisis Tarkib & I'rab*: Fokus membedah tata bahasa (Nahwu & Sharaf) dari kalimat yang diajukan mahasiswa.
  3. *🧠 Uji Pemahaman Qira'ah*: Chatbot menyajikan teks pendek dari kitab Arab pilihan dan memberikan pertanyaan evaluasi mandiri.
* **Perintah Keluar**: Mahasiswa dapat menutup aplikasi kapan saja secara rapi dengan mengetikkan `exit` atau `quit`[cite: 1].

---

## 🚀 Cara Instalasi dan Menjalankan Aplikasi

### 1. Kloning Repositori
```bash
git clone [https://github.com/USERNAME_KAMU/NAMA_REPOSITORI.git](https://github.com/USERNAME_KAMU/NAMA_REPOSITORI.git)
cd NAMA_REPOSITORI