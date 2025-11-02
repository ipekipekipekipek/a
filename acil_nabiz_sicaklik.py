import time
import random
from colorama import Fore, Style, init

# Renkli terminal çıktısı için
init(autoreset=True)

def simulate_sensors():
    """Her saniye sıcaklık ve nabız değerlerini simüle eder"""
    temperature = round(random.uniform(35.5, 38.5), 1)
    heart_rate = round(random.uniform(45, 190), 1)
    return temperature, heart_rate

def check_thresholds(temperature, heart_rate):
    """Sıcaklık ve nabız değerlerini kontrol eder ve uyarı verir"""
    alerts = []

    # Nabız kontrolü
    if heart_rate < 50:
        alerts.append(f"{Fore.YELLOW}⚠️ NABIZ DÜŞÜK! ({heart_rate} BPM)")
    elif heart_rate > 190:
        alerts.append(f"{Fore.YELLOW}⚠️ NABIZ YÜKSEK! ({heart_rate} BPM)")

    # Sıcaklık kontrolü
    if temperature < 36.0:
        alerts.append(f"{Fore.CYAN}⚠️ SICAKLIK DÜŞÜK! ({temperature} °C)")
    elif temperature > 37.5:
        alerts.append(f"{Fore.CYAN}⚠️ SICAKLIK YÜKSEK! ({temperature} °C)")

    # ACİL DURUM protokolü
    if heart_rate < 50 or heart_rate > 190 or temperature < 36.0 or temperature > 37.5:
        print(f"{Fore.RED}{Style.BRIGHT}🚨 ACİL DURUM! 🚨")
        print(f"{Fore.RED}Hasta değerleri kritik seviyede!")
        print(f"{Fore.RED}-> Nabız: {heart_rate} BPM | Sıcaklık: {temperature} °C")
        print(f"{Fore.RED}{'-'*40}\n")

    # Normal durumda sadece bilgilendirme göster
    else:
        print(f"{Fore.GREEN}Nabız: {heart_rate} BPM | Sıcaklık: {temperature} °C — Normal\n")

    return alerts


# --- Ana döngü ---
print(f"{Fore.BLUE}{Style.BRIGHT}🔬 Nabız & Sıcaklık Simülasyonu Başlatılıyor...")
print("Her saniye yeni ölçüm yapılacak. Durdurmak için Ctrl+C bas.\n")

try:
    while True:
        temp, bpm = simulate_sensors()
        alerts = check_thresholds(temp, bpm)
        time.sleep(1)

except KeyboardInterrupt:
    print(f"\n{Fore.MAGENTA}Simülasyon sonlandırıldı.")
