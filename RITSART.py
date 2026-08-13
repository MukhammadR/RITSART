import random
print("\n--- *** RITSART *** ---")

print("_________________________")
print("| ** O'yin qoidalari ** |\n| Harakat: W/A/S/D      | \n| Davolanish: E         |\n| Chiqish: Q            |")
print("-------------------------")
class Odam:
    qollari =2
    oyoqari =2

class Dushman(Odam):
    belgi ="?"
    zarar = 0

class Goblin(Dushman):
    belgi ="G"
    zarar = 15

class Dev(Dushman):
    belgi ="D"
    zarar = 25

class Askar(Dushman):
    belgi ="S"
    zarar = 5

class Ajdar(Dushman):
    belgi ="A"
    zarar = 45

class Jangchi(Odam):
    energiya = 100

    def jang_qil(self,dushman):
        self.energiya -= dushman.zarar
        self.energiya = max(self.energiya,0)
        print("__________________________________________")
        print(f"{dushman.belgi} bilan jangda {dushman.zarar} energiya yoqotildi, \n{self.energiya} qoldi")
        print("__________________________________________")
        if self.energiya == 0:
            print("__________________________________________")
            print("RITSART yiqildi! Oyin tugadi.")
            print("__________________________________________")

class Shifokor(Odam):
    dorilar = ["Trimol","Suv","Aspirin","Bint"]
    energiya_miqdori = 20

    def davola(self):
        if len(self.dorilar)>0:
            dori = self.dorilar.pop()
            self.energiya += self.energiya_miqdori
            self.energiya = min(self.energiya, 100)
            print("__________________________________________")
            print(f"{dori} Yordamida davolandi! +{self.energiya_miqdori} energiya")
            print(f"Hozir energiya {self.energiya}")
            print("__________________________________________")
        else:
            print("__________________________________________")
            print("Dori qolmadi!")
            print("__________________________________________")

class JangchiShifokor(Jangchi,Shifokor):
    def __init__(self,x,y):
        self.x = x
        self.y = y

Superman = JangchiShifokor(6, 6)


QATOR_SONI = 12
USTUN_SONI = 12


xarita = [["." for ustun in range(USTUN_SONI)] for qator in range(QATOR_SONI)]
xarita[Superman.y][Superman.x] = "🥷"

for i in range(4):
    joylashtirilmadi = True
    while joylashtirilmadi:
        x = random.randint(0, USTUN_SONI - 1)
        y = random.randint(0, QATOR_SONI - 1)

        if xarita[y][x] == ".":
            xarita[y][x] = "$"
            joylashtirilmadi = False

belgi_dushman = {"G": Goblin(),"D": Dev(), "S": Askar(), "A": Ajdar()}

dushmanlar_royxati = [
    ("G", Goblin()),("G", Goblin()),
    ("D", Dev()), ("D", Dev()),
    ("S", Askar()), ("S", Askar()),("S", Askar()),("S", Askar()),("S", Askar()),
    ("A", Ajdar()),("A", Ajdar()),
]

for belgi, obyekt in dushmanlar_royxati:
    joylashtirilmadi = True
    while joylashtirilmadi:
        x = random.randint(0,USTUN_SONI-1)
        y = random.randint(0,QATOR_SONI-1)

        if xarita[y][x] == ".":
            xarita[y][x] = belgi
            joylashtirilmadi = False

def dushman_qoldimi():
    for qator in xarita:
        for katak in qator:
            if katak in belgi_dushman:
                return True
    return False


def maydon():
    print(f"\n|  HP: {Superman.energiya}/100 | Aptechka: {len(Superman.dorilar)}  |")
    for qator in xarita:
        print("  ".join(qator))

while True:
    maydon()

    harakat = input("\nYuring: ")

    if harakat == "q":
        print("\n______________________")
        print("O'yin tugadi!")
        print("______________________")
        break
    elif harakat == "e":
        Superman.davola()
        continue

    xarita[Superman.y][Superman.x] = "."

    if harakat == "w":
        if Superman.y -1 >=0:
            nishon = xarita[Superman.y-1][Superman.x]
            if nishon in belgi_dushman:
                dushman = belgi_dushman[nishon]
                Superman.jang_qil(dushman)
                xarita[Superman.y -1][Superman.x] = "."
                if Superman.energiya == 0:
                    xarita[Superman.y][Superman.x] = "🥷"
                    maydon()
                    break
                if not dushman_qoldimi():
                    maydon()
                    print("\n🎉 G'ALABA! Barcha dushmanlar yengildi! 🎉")
                    break
            elif nishon == "$":
                Superman.energiya = min(Superman.energiya + 10, 100)
                print("__________________________________________")
                print(f"$ topding! +10 energiya, hozir {Superman.energiya}")
                print("__________________________________________")
                xarita[Superman.y - 1][Superman.x] = "."
                Superman.y -= 1
            else:
                Superman.y -= 1
        else:
            print("____________________________")
            print("Chegaradan chiqib bo'lmaydi!")
            print("____________________________")

    elif harakat == "s":
        if Superman.y +1 < QATOR_SONI:
            nishon = xarita[Superman.y + 1][Superman.x]
            if nishon in belgi_dushman:
                dushman = belgi_dushman[nishon]
                Superman.jang_qil(dushman)
                xarita[Superman.y + 1][Superman.x] = "."
                if Superman.energiya == 0:
                    xarita[Superman.y][Superman.x] = "🥷"
                    maydon()
                    break
                if not dushman_qoldimi():
                    maydon()
                    print("\n🎉 G'ALABA! Barcha dushmanlar yengildi! 🎉")
                    break
            elif nishon == "$":
                Superman.energiya = min(Superman.energiya + 10, 100)
                print("__________________________________________")
                print(f"$ topding! +10 energiya, hozir {Superman.energiya}")
                print("__________________________________________")
                xarita[Superman.y + 1][Superman.x] = "."
                Superman.y += 1
            else:
                Superman.y += 1
        else:
            print("____________________________")
            print("Chegaradan chiqib bo'lmaydi!")
            print("____________________________")

    elif harakat == "a":
        if Superman.x -1 >=0:
            nishon = xarita[Superman.y][Superman.x - 1]
            if nishon in belgi_dushman:
                dushman = belgi_dushman[nishon]
                Superman.jang_qil(dushman)
                xarita[Superman.y][Superman.x - 1] = "."
                if Superman.energiya == 0:
                    xarita[Superman.y][Superman.x] = "🥷"
                    maydon()
                    break
                if not dushman_qoldimi():
                    maydon()
                    print("\n🎉 G'ALABA! Barcha dushmanlar yengildi! 🎉")
                    break
            elif nishon == "$":
                Superman.energiya = min(Superman.energiya + 10, 100)
                print("__________________________________________")
                print(f"$ topding! +10 energiya, hozir {Superman.energiya}")
                print("__________________________________________")
                xarita[Superman.y][Superman.x - 1] = "."
                Superman.x -= 1
            else:
                Superman.x -= 1
        else:
            print("____________________________")
            print("Chegaradan chiqib bo'lmaydi!")
            print("____________________________")

    elif harakat == "d":
        if Superman.x +1 < USTUN_SONI:
            nishon = xarita[Superman.y][Superman.x + 1]
            if nishon in belgi_dushman:
                dushman = belgi_dushman[nishon]
                Superman.jang_qil(dushman)
                xarita[Superman.y][Superman.x + 1] = "."
                if Superman.energiya == 0:
                    xarita[Superman.y][Superman.x] = "🥷"
                    maydon()
                    break
                if not dushman_qoldimi():
                    maydon()
                    print("\n🎉 G'ALABA! Barcha dushmanlar yengildi! 🎉")
                    break
            elif nishon == "$":
                Superman.energiya = min(Superman.energiya + 10, 100)
                print("__________________________________________")
                print(f"$ topding! +10 energiya, hozir {Superman.energiya}")
                print("__________________________________________")
                xarita[Superman.y][Superman.x + 1] = "."
                Superman.x += 1
            else:
                Superman.x += 1
        else:
            print("____________________________")
            print("Chegaradan chiqib bo'lmaydi!")
            print("____________________________")

    else:
        print("__________________________________________")
        print("Noto'g'ri tugma! w/a/s/d dan birini bosing!")
        print("__________________________________________")
    xarita[Superman.y][Superman.x] = "🥷"