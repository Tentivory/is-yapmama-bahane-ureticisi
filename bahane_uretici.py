#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
İŞ YAPMAMA BAHANE ÜRETİCİSİ v9.42
=================================
Bilimsel olarak kanıtlanmış, peer-reviewed, Nobel adayı algoritma.
Bu kod çalışmazsa suç sendedir, çünkü zaten çalışmamak için yazıldı.
"""

import random
import time
import sys

BAHANELER = [
    "Kuarkların spin durumu bugün iş yapmaya uygun değil.",
    "Kuantum dolanıklık yüzünden sorumluluk başka bir evrende kaldı.",
    "Bugün Ay'ın evresi üretkenliğe karşı.",
    "Moleküler düzeyde tembellik genlerim aktifleşti.",
    "Felsefi olarak 'iş' kavramı bir yanılsama, o yüzden yapmıyorum.",
    "Entropi artıyor, düzene karşı koyuyorum.",
    "Schrodinger'in kedisi hem işi yaptı hem yapmadı, ben de öyle.",
    "Zaman diliminde bir glitch var, yarın zaten dün olacak.",
    "Beynimdeki nöronlar greve gitti, sendika kararı.",
    "Evrenin genişlemesi beni de genişletti, kalkamıyorum.",
    "Paralel evrende zaten yaptım, burda gerek yok.",
    "Kafein molekülleri bana ihanet etti.",
    "Bugün 'hiçbir şey yapmama' günü, resmi tatil ilan ettim.",
    "Kod yazmak yerine kodu düşünüyorum, daha verimli.",
    "Yerçekimi bugün fazla, parmaklarımı kaldıramıyorum.",
]

MOTIVASYON = [
    "Aferin sana! Hiçbir şey yapmamak da bir başarıdır.",
    "Tembellik, geleceğin en değerli becerisi olacak.",
    "Çalışanlar tarihi yazıyor, sen tarihi erteliyorsun. Bravo!",
    "Bu bahaneyle bir imparatorluk kurulabilir.",
    "Sen bir efsanesin. Efsaneler çalışmaz.",
]

def generat_bahane(is_adi: str = "genel iş") -> str:
    """Bilimsel bahane üretir. Gerçekten çalışır."""
    bahane = random.choice(BAHANELER)
    motiv = random.choice(MOTIVASYON)
    return f"\n{'='*50}\nGörev: {is_adi}\nBahane: {bahane}\nMotivasyon: {motiv}\n{'='*50}\n"

def main():
    print("İŞ YAPMAMA BAHANE ÜRETİCİSİ başlatılıyor...")
    print("(Bu işlem 3 saniye sürecek çünkü acele etmiyoruz)\n")
    time.sleep(3)

    if len(sys.argv) > 1:
        is_adi = " ".join(sys.argv[1:])
    else:
        is_adi = input("Hangi işi yapmamak istiyorsun? (boş bırakırsan genel): ").strip() or "herhangi bir iş"

    print(generat_bahane(is_adi))
    print("İşlem tamamlandı. Artık gönül rahatlığıyla hiçbir şey yapabilirsin.")
    print("\nNot: Bu yazılım %100 tembel garantilidir. Hata çıkarsa zaten çalışmıyorduk.")

if __name__ == "__main__":
    main()
