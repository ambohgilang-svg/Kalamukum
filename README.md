# Kalamukum Chatbot - Pembelajaran Maharah Kalam (Tingkat Pemula)

Proyek ini merupakan tugas Ujian Akhir Semester (UAS) untuk mata kuliah Pembelajaran Bahasa Arab Berbasis AI, Program Studi Pendidikan Bahasa Arab Semester 6[cite: 1]. Chatbot ini dirancang menggunakan bahasa pemrograman Python dan diintegrasikan dengan Large Language Model (LLM) melalui API key[cite: 1].

## 👤 Identitas Mahasiswa
* **Nama:** [Sofia Hafar Raihanun Febrian]
* **NIM:** [1232030114]
* **Program Studi:** Pendidikan Bahasa Arab (PBA) - Semester 6[cite: 1]

## 🎯 Maharah dan Level yang Dipilih
* **Maharah Fokus:** Maharah Kalam (Keterampilan Berbicara / *Muhadatsah Bot*)[cite: 1]
* **Target Pengguna:** Tingkat Pemula (*Mubtadi'*)[cite: 1]

### Alasan Pemilihan Maharah dan Level:
1. Pembelajar bahasa Arab tingkat pemula seringkali merasa takut salah dan kurang percaya diri saat ingin mencoba berbicara (*al-kalam*). Chatbot ini hadir sebagai partner interaktif tanpa tekanan.
2. Memberikan koreksi secara lembut dan edukatif ketika pengguna keliru menyusun kalimat.
3. Seluruh kosakata, tema, dan gaya bahasa dibatasi agar sesuai dengan kurikulum tepercaya dari **Kitab Al-Arabiyyah Baina Yadaik (Jilid 1)**.

## ⚡ Fitur-Fitur Utama Aplikasi
1. **Antarmuka Percakapan Interaktif di Terminal:** Didukung oleh library `rich` sehingga menghasilkan paduan warna teks dan panel box yang rapi[cite: 1].
2. **Riwayat Percakapan (Conversation History):** Menggunakan model chat berantai kontekstual dalam satu sesi[cite: 1].
3. **3 Mode/Topik Pembelajaran Berbasis Kitab Al-Arabiyyah Baina Yadaik:**
   * **Mode 1:** *At-Tahiyyah wa At-Ta'aruf* (التحية والتعارف - Perkenalan dasar)[cite: 1].
   * **Mode 2:** *Al-Usrah* (الأسرة - Silsilah keluarga dan profesi)[cite: 1].
   * **Mode 3:** *Al-Hayat Al-Yaumiyyah* (الحياة اليومية - Rutinitas harian)[cite: 1].
4. **Pesan Pembuka (Greeting) Otomatis:** Chatbot menyapa hangat menggunakan salam islami di awal sesi[cite: 1].
5. **Perintah Keluar Aplikasi:** Deteksi otomatis kata kunci `exit` atau `quit`[cite: 1].

## 🔑 Layanan API yang Digunakan
* **Google Gemini API** (`gemini-1.5-flash`) via Google AI Studio[cite: 1].

## 🛠️ Cara Instalasi dan Menjalankan Aplikasi

1. Install library Python yang dibutuhkan:
```bash
   pip install -r requirements.txt