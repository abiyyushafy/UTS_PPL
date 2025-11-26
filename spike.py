import time
import sys
from datetime import datetime
import random
from colorama import Fore, Style, init

init(autoreset=True) 

TARGET_CYCLE_TIME = 2.0 
MAX_FACTOR = 8 
MAX_ITERATIONS = 3

SYMBOL_COLORS = [Fore.RED, Fore.GREEN, Fore.BLUE, Fore.YELLOW, Fore.MAGENTA, Fore.CYAN, Fore.WHITE]

def get_length(i, scale='quadratic'):
    """Menghitung panjang garis (i*i)."""
    return i * i

def print_colored_pattern(character, length):
    """
    Mencetak pola di mana setiap karakter (simbol) memiliki warna yang dipilih
    secara ACAK dari SYMBOL_COLORS.
    """
    colored_output = ""
    
    for i in range(length):
        random_color = random.choice(SYMBOL_COLORS)
        
        colored_output += random_color + character
        
    print(colored_output)


def run_spike_pattern_focused(iteration_count):
    """Menjalankan satu siklus pola dengan 3 fitur automasi, termasuk warna acak."""
    
    current_hour = datetime.now().hour
    if 6 <= current_hour < 18:
        character = '#' 
        time_mode = "Siang"
    else:
        character = '~'
        time_mode = "Malam"

    print(f"\n[Mode: {time_mode}] Menggunakan karakter: '{character}'")

    max_length = get_length(MAX_FACTOR)
    
    start_cycle_time = time.time()
    total_suggested_sleep = 0
    
    for i in range(1, MAX_FACTOR + 1):
        length = get_length(i)
        wait_time = (0.5 * (max_length - length) / max_length) + 0.05
        total_suggested_sleep += wait_time
        
        print_colored_pattern(character, length)
        
        time.sleep(wait_time)

    for i in range(MAX_FACTOR - 1, 1, -1):
        length = get_length(i)
        wait_time = (0.5 * (max_length - length) / max_length) + 0.05
        total_suggested_sleep += wait_time
        
        print_colored_pattern(character, length)
        
        time.sleep(wait_time)

    actual_cycle_time = time.time() - start_cycle_time
    time_difference = actual_cycle_time - total_suggested_sleep
    
    print(Style.BRIGHT + Fore.WHITE + "\n--- Laporan Kalibrasi Otomatis ---")
    print(f"Total Jeda Terencana: {total_suggested_sleep:.3f}s")
    print(f"Waktu Siklus Aktual: {actual_cycle_time:.3f}s")
    print(f"Overhead Sistem: {time_difference:.3f}s")
    
    if actual_cycle_time > TARGET_CYCLE_TIME:
        print(Fore.RED + f"⚠️ PERINGATAN: Siklus > {TARGET_CYCLE_TIME}s. Sistem mungkin sedang sibuk.")
    else:
        print(Fore.GREEN + f"✅ STATUS: Siklus sesuai target.")
    print("----------------------------------\n")


if __name__ == "__main__":
    
    print("Memulai program dengan pola warna simbol acak...")
    
    iteration_count = 0
    try:
        while iteration_count < MAX_ITERATIONS:
            run_spike_pattern_focused(iteration_count)
            iteration_count += 1
            
    except KeyboardInterrupt:
        print("\nProgram dihentikan oleh pengguna.")
        sys.exit()

    print("\nSemua iterasi automasi selesai.")