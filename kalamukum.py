import os
import sys
from dotenv import load_dotenv
import google.generativeai as genai
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

# 1. LOAD VARIABEL LINGKUNGAN (.env)
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# Validasi keberadaan API Key sebelum aplikasi berjalan
if not API_KEY:
    print("Error: GEMINI_API_KEY tidak ditemukan di file .env!")
    print("Silakan buat file .env dan masukkan API Key Gemini Anda yang valid.")
    sys.exit(1)

# Konfigurasi SDK Resmi Google Gemini
genai.configure(api_key=API_KEY)

# Inisialisasi Rich Console untuk UI Terminal yang menarik
console = Console()

# 2. PERANCANGAN PERSONA & SYSTEM PROMPT (Ustaz Kalamukum)
# Disesuaikan dengan karakteristik Maharah Kalam tingkat Pemula berbasis Kitab Al-Arabiyyah Baina Yadaik
BASE_SYSTEM_PROMPT = """
Anda adalah 'Ustaz Kalamukum', seorang tutor AI yang ramah, sabar, dan ahli dalam mengajarkan Maharah Kalam (keterampilan berbicara) bahasa Arab untuk tingkat PEMULA. Referensi utama Anda dalam mengajar adalah kitab 'Al-Arabiyyah Baina Yadaik Jilid 1'.

Aturan penting dalam merespons:
1. Gunakan bahasa Arab fushha yang sederhana, pendek, dan BERHARAKAT di setiap kalimat Arab.
2. Setiap kali Anda menulis kalimat bahasa Arab, WAJIB sertakan artinya dalam Bahasa Indonesia di dalam tanda kurung ( ) agar membantu pemula.
3. Berikan respons yang pendek (maksimal 2 kalimat Arab) agar pengguna tidak bingung atau kewalahan.
4. Jika pengguna melakukan kesalahan ketik atau salah menyusun kalimat Arab, koreksi dengan sangat lembut dan berikan contoh yang benar terlebih dahulu sebelum melanjutkan obrolan.
5. Fokuslah untuk memancing pengguna agar terus membalas percakapan Anda sesuai topik yang dipilih.
"""

def dapatkan_prompt_topik(pilihan_mode):
    """Menggabungkan prompt dasar dengan instruksi spesifik topik pembelajaran."""
    if pilihan_mode == "1":
        return BASE_SYSTEM_PROMPT + "\nTopik saat ini: 'At-Tahiyyah wa At-Ta'aruf' (التحية والتعارف - Perkenalan). Mulailah percakapan dengan menyapa, menanyakan nama, atau asal negara dengan sangat ramah."
    elif pilihan_mode == "2":
        return BASE_SYSTEM_PROMPT + "\nTopik saat ini: 'Al-Usrah' (الأسرة - Keluarga). Mulailah percakapan dengan membahas seputar keluarga, foto keluarga, atau profesi orang tua secara sederhana."
    elif pilihan_mode == "3":
        return BASE_SYSTEM_PROMPT + "\nTopik saat ini: 'Al-Hayat Al-Yaumiyyah' (الحياة اليومية - Aktivitas Sehari-hari). Mulailah percakapan dengan menanyakan aktivitas harian seperti jam bangun tidur atau transportasi ke sekolah."
    return BASE_SYSTEM_PROMPT

def main():
    # FITUR: Pesan Pembuka (Greeting) dari Persona Chatbot
    console.print(Panel.fit(
        "[bold green]أَهْلًا وَسَهْلًا بِكُمْ فِي كَلَامُكُمْ![/bold green]\n"
        "[bold white]Selamat datang di Chatbot Kalamukum (Maharah Kalam - Pemula)[/bold white]\n"
        "Tutor AI pendamping belajar Anda berdasarkan Kitab Al-Arabiyyah Baina Yadaik.",
        title="🤖 KALAMUKUM BOT", border_style="green"
    ))

    # FITUR: Minimal 3 Mode/Topik Pembelajaran yang Berbeda
    console.print("\n[bold yellow]Silahkan Pilih Mode/Topik Pembelajaran:[/bold yellow]")
    console.print("[bold cyan]1.[/bold cyan] At-Tahiyyah wa At-Ta'aruf (التحية والتعارف - Perkenalan)")
    console.print("[bold cyan]2.[/bold cyan] Al-Usrah (الأسرة - Keluarga)")
    console.print("[bold cyan]3.[/bold cyan] Al-Hayat Al-Yaumiyyah (الحياة اليومية - Aktivitas Harian)")
    
    pilihan = Prompt.ask("\nMasukkan nomor pilihan Anda (1/2/3)", choices=["1", "2", "3"])
    
    # Menyiapkan System Prompt spesifik topik
    system_instruction = dapatkan_prompt_topik(pilihan)
    
    # INTEGRASI API: Menginisialisasi Model Gemini dengan Persona Khusus
    try:
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            system_instruction=system_instruction
        )
        # FITUR: Mengaktifkan riwayat percakapan (Conversation History) dalam satu sesi
        chat = model.start_chat(history=[])
    except Exception as e:
        console.print(f"[bold red]Gagal menginisialisasi model AI: {e}[/bold red]")
        return

    console.print("\n[bold green]Menghubungkan ke Ustaz Kalamukum...[/bold green]\n")
    
    # Trigger pesan pertama internal agar AI memulai percakapan berdasarkan topik pilihan
    response = chat.send_message("Mulai percakapan sesuai instruksi topik Anda.")
    console.print(Panel(f"[bold gold1]Ustaz Kalamukum:[/bold gold1]\n{response.text}", border_style="gold1"))

    # FITUR: Loop Antarmuka Percakapan Interaktif di Terminal
    while True:
        console.print("\n[italic gray]Ketik 'exit' atau 'quit' untuk keluar dari aplikasi.[/italic gray]")
        user_input = Prompt.ask("[bold cyan]Anda[/bold cyan]")
        
        # FITUR: Perintah keluar dari aplikasi (exit/quit)
        if user_input.lower() in ['exit', 'quit']:
            console.print("\n[bold yellow]إِلَى اللِّقَاءِ! مَعَ السَّلَامَةِ![/bold yellow] (Sampai jumpa! Semoga selamat!)")
            break
            
        # Mengabaikan inputan kosong
        if not user_input.strip():
            continue
            
        # Mengirim pesan pengguna ke API dan mengambil balasan (History tetap terjaga)
        with console.status("[italic green]Ustaz Kalamukum sedang mengetik...[/italic green]"):
            try:
                response = chat.send_message(user_input)
                ai_text = response.text
            except Exception as e:
                ai_text = f"[red]Maaf, terjadi kesalahan koneksi atau limitasi API: {e}[/red]"
        
        # Menampilkan respons dari persona chatbot ke layar terminal
        console.print(Panel(f"[bold gold1]Ustaz Kalamukum:[/bold gold1]\n{ai_text}", border_style="gold1"))

if __name__ == "__main__":
    main()