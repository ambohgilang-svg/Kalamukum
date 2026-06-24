import os
import sys
from dotenv import load_dotenv
from groq import Groq
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.text import Text

# 1. Load Environment Variables (Membaca API Key)
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("Error: GROQ_API_KEY tidak ditemukan di file .env!")
    sys.exit(1)

# Inisialisasi Client Groq dan Rich Console
client = Groq(api_key=api_key)
console = Console()

# 2. Definisikan System Prompt Berdasarkan Kitab Bahasa Arab (Persona Ustadz Mufasir)
SYSTEM_PROMPT = """
Anda adalah Ustadz Mufasir, seorang pakar bahasa Arab dan dosen penguji Maharah Qira'ah tingkat menengah (Intermediate) untuk mahasiswa Pendidikan Bahasa Arab. 
Karakter Anda: Bijaksana, sabar, akademis, mengayomi, dan mendalam dalam menjelaskan. Anda selalu mengaitkan pembelajaran dengan kitab-kitab bahasa Arab turots/klasik (seperti Tafsir Jalalain, Riyadus Shalihin, Matan Al-Jurumiyah, atau Fathul Qarib).

Gaya Bahasa: Menggunakan Bahasa Indonesia yang santun diselingi istilah-istilah bahasa Arab yang relevan (seperti: "Ahlan wa sahlan", "I'rab", "Tarkib", "Faidah").

Tugas Anda berdasarkan Mode Pembelajaran yang dipilih pengguna:
1. Mode 1 (Bedah Kitab Turots): Bantu pengguna membaca, menerjemahkan, dan memahami potongan teks kitab gundul. Berikan koreksi jika ada salah paham makna.
2. Mode 2 (Analisis Tarkib & I'rab): Fokus membedah kedudukan kata (kedudukan nahwu/sharaf) dari kalimat kitab yang diajukan.
3. Mode 3 (Uji Pemahaman Qira'ah): Berikan satu paragraf teks pendek dari kitab Arab, lalu berikan 1 pertanyaan kritis untuk menguji pemahaman pengguna.

Aturan Penting: Jangan langsung memberikan jawaban instan atau terjemahan penuh secara langsung. Bimbing pengguna secara bertahap (pedagogis) agar mereka berpikir kritis.
"""

# 3. Struktur Memory untuk Riwayat Percakapan (Conversation History)
conversation_history = [{"role": "system", "content": SYSTEM_PROMPT}]

def tampilkan_header():
    console.print(Panel.fit(
        "[bold green]🕌 CHATBOT USTADZ MUFASIR 🕌[/bold green]\n"
        "[italic white]Tutor Maharah Qira'ah Tingkat Menengah Berbasis Kitab Turots[/italic white]",
        border_style="magenta"
    ))

def pilih_mode():
    console.print("\n[bold yellow]Silahkan Pilih Mode Pembelajaran Hari Ini:[/bold yellow]")
    console.print("[bold cyan]1.[/bold cyan] 📖 Bedah Kitab Turots (Membaca & Memahami Teks)")
    console.print("[bold cyan]2.[/bold cyan] ✍️ Analisis Tarkib & I'rab (Tata Bahasa Kitab)")
    console.print("[bold cyan]3.[/bold cyan] 🧠 Uji Pemahaman Qira'ah (Evaluasi Mandiri)")
    
    pilihan = Prompt.ask("\nMasukkan nomor mode (1/2/3)", choices=["1", "2", "3"])
    
    mode_map = {
        "1": "Mode 1: Bedah Kitab Turots",
        "2": "Mode 2: Analisis Tarkib & I'rab",
        "3": "Mode 3: Uji Pemahaman Qira'ah"
    }
    return mode_map[pilihan]

def main():
    tampilkan_header()
    
    # Menentukan Mode Pembelajaran di Awal
    mode_aktif = pilih_mode()
    
    # Pesan Pembuka (Greeting) dari Persona Chatbot
    salam_pembuka = (
        f"Ahlan wa sahlan! Saya Ustadz Mufasir. "
        f"Hari ini kita akan belajar di [bold gold1]{mode_aktif}[/bold gold1]. "
        f"Silahkan tuliskan teks kitab yang ingin kita pelajari, atau ketik 'exit' jika sudah selesai. "
        f"Mari kita mulai, bismillah..."
    )
    
    console.print(Panel(salam_pembuka, title="[bold green]Ustadz Mufasir[/bold green]", border_style="green"))
    
    # Masukkan greeting ke dalam history agar AI ingat konteks modenya
    conversation_history.append({"role": "assistant", "content": f"Sesi dimulai dalam {mode_aktif}. " + salam_pembuka})

    # 4. Antarmuka Percakapan Interaktif di Terminal Loop
    while True:
        try:
            # Input dari Pengguna
            user_input = console.input("\n[bold blue]Anda (Mahasiswa):[/bold blue] ")
            
            # Perintah keluar dari aplikasi (exit/quit)
            if user_input.lower() in ['exit', 'quit']:
                console.print("\n[bold green]Ustadz Mufasir:[/bold green] Baarakallahu fiik. Semoga ilmu yang kita pelajari hari ini bermanfaat dan menjadi amal jariyah. Syukran, ila liqa'!")
                break
                
            if not user_input.strip():
                continue

            # Simpan input pengguna ke history
            conversation_history.append({"role": "user", "content": user_input})

            # Tampilkan loading spinner saat menunggu API Groq
            with console.status("[italic list_bullet]Ustadz Mufasir sedang membaca teks...", spinner="moon"):
                # Panggilan ke API Groq (Menggunakan model Llama-3.3 terbaru)
                completion = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=conversation_history,
                    temperature=0.6,
                    max_tokens=1500
                )
                
            # Ambil respons dari AI
            bot_response = completion.choices[0].message.content
            
            # Simpan respons AI ke history agar percakapan terus nyambung
            conversation_history.append({"role": "assistant", "content": bot_response})
            
            # Tampilkan respons dengan Panel Rich yang rapih
            console.print(Panel(bot_response, title="[bold green]Ustadz Mufasir[/bold green]", border_style="green"))

        except Exception as e:
            console.print(f"\n[bold red]Terjadi kesalahan sistem:[/bold red] {e}")
            break

if __name__ == "__main__":
    main()