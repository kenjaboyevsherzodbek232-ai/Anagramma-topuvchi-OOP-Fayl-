class SozlarBazasi:
    def __init__(self, fayl_nomi):
        self.fayl_nomi = fayl_nomi
        self.sozlar = []
        self.anagrammalar = {}

    def fayldan_oqish(self):
        """Fayldagi barcha so'zlarni ro'yxatga o'qib oladi."""
        try:
            with open(self.fayl_nomi, 'r', encoding='utf-8') as fayl:
                for qator in fayl:
                    soz = qator.strip().lower()
                    if soz:
                        self.sozlar.append(soz)
        except FileNotFoundError:
            print(f"Xatolik: '{self.fayl_nomi}' fayli topilmadi!")

    def anagrammalarga_ajratish(self):
        """So'zlarni sorted() va dict yordamida anagramma guruhlariga ajratadi."""
        self.anagrammalar.clear()
        
        for soz in self.sozlar:
            # So'z harflarini alifbo tartibida saralab, kalit (key) yasaymiz
            kalit = "".join(sorted(soz))
            
            if kalit not in self.anagrammalar:
                self.anagrammalar[kalit] = []
            
            # Bir xil so'zlar takrorlanmasligi uchun tekshiramiz
            if soz not in self.anagrammalar[kalit]:
                self.anagrammalar[kalit].append(soz)

    def natijani_chiqarish(self):
        """Topilgan anagramma guruhlarini ekranga chiqaradi."""
        print("Topilgan anagramma guruhlari:\n")
        topildi = False
        for guruh in self.anagrammalar.values():
            # Faqat 2 ta va undan ko'p anagrammasi bor so'zlarni chiqarish
            if len(guruh) > 1:
                print(f"- {', '.join(guruh)}")
                topildi = True
                
        if not topildi:
            print("Faylda anagramma so'zlar topilmadi.")


# Dasturni ishga tushirish
if __name__ == "__main__":
    baza = SozlarBazasi("sozlar.txt")
    baza.fayldan_oqish()
    baza.anagrammalarga_ajratish()
    baza.natijani_chiqarish()
