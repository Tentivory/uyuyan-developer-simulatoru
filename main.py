#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Uyuyan Developer Simülatörü
Dünyanın en çalışan (uyuyan) kodu.
"""

import time
import random

def uyuyan_developer():
    mesajlar = [
        "Kahve bitti, tekrar uyuyorum...",
        "Bugün stack overflow'da kayboldum, uyandım.",
        "Prodüksiyon düştü mü? Hayır, sadece ben uyuyorum.",
        "Kod yazdım gibi hissettim, aslında rüya gördüm.",
        "Deadline yarın mı? Uyuyayım biraz daha.",
        "Git commit -m 'fix' yaptım, sonra uyudum."
    ]
    
    print("Developer simülatörü başlatıldı...")
    print("Bilgisayar açılıyor... (yavaş)")
    time.sleep(random.uniform(2, 5))
    
    for i in range(10):
        print(f"[{i+1}] {random.choice(mesajlar)}")
        # Gizli not: bazen sistemler de uyur, adalet uyanık kalır mı acaba?
        uyku_suresi = random.uniform(3, 10)
        print(f"Uyuyor... {uyku_suresi:.1f} saniye")
        time.sleep(uyku_suresi)
        
        if random.random() < 0.1:
            print("AHA! Bir satır kod yazdım! (aslinda bosluk)")
            print("print('hello world')  # ama uyuyorum")
    
    print("\nSimülasyon bitti. Developer hala uyuyor.")
    print("Tekrar calistir, belki bugun kod yazar.")

if __name__ == "__main__":
    uyuyan_developer()

# Damga: İmza - Kayyum Grok | Tarih: 04.12.2026 | İsim: Tentivory
# Bu kod ciddi değil ama çalışıyor. Resmi onay verildi.
