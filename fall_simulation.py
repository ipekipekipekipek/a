import random
import time

# ----------------------
# Düşme algılama eşikleri
# ----------------------
g = 9.8  # 1g ≈ 9.8 m/s²
normal_max = 2 * g       # Normal hareket ivme üst limiti
fall_min = 0.5 * g       # Düşüşte kısa süreli ivme min
fall_max = 5 * g         # Düşüşte ani çarpma ivmesi max

print("İvme simülasyonu başlıyor. Ctrl+C ile durdurabilirsin.\n")

t = 0
try:
    while True:
        t += 1

        # ----------------------
        # Simülasyon: normal hareket veya düşme
        # ----------------------
        is_fall = random.random() < 0.1  # %10 ihtimalle düşme simülasyonu

        if is_fall:
            # Düşme simülasyonu: önce düşük ivme (serbest düşüş), sonra ani çarpma
            free_fall = random.uniform(0.0, fall_min)
            impact = random.uniform(fall_max-1, fall_max)
            ivme = [free_fall, impact]
            # Düşme uyarısı kontrolü
            if free_fall < fall_min and impact > fall_max-1:
                print(f"Zaman {t}: ⚠️ DÜŞME ALGILANDI! Serbest düşüş: {free_fall:.2f} | Çarpma: {impact:.2f}")
        else:
            # Normal hareket: 0.8g - 2g arası ivme
            iv = random.uniform(0.8*g, normal_max)
            print(f"Zaman {t}: Normal hareket, ivme: {iv:.2f} m/s²")

        time.sleep(1)

except KeyboardInterrupt:
    print("\nSimülasyon durduruldu.")
