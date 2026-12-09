
import random

# =========================
# STARTA SPELET
# =========================

print("=========================")
print("       KODVALVET")
print("=========================")

namn = input("Vad heter du? ")

energi = 100
poang = 0
runda = 1
spelet_pagar = True

print("\nVälkommen", namn.upper())
print("Du är instängd i ett laboratorium.")
print("Samla 100 poäng för att fly!")
print("Du börjar med 100 energi.")

# =========================
# SPELETS HUVUDMENY
# =========================

while spelet_pagar:

    print("\n-------------------------")
    print("Runda:", runda)
    print("Energi:", energi)
    print("Poäng:", poang)
    print("-------------------------")

    print("\nVad vill du göra?")
    print("1. Utforska")
    print("2. Vila")
    print("3. Visa status")
    print("4. Avsluta")

    val = input("Välj: ")

    # =========================
    # VAL 1 - UTFORSKA
    # =========================

    if val == "1":

        print("\nDu utforskar laboratoriet.")
        energi = energi - 5

        for rum in range(1, 4):

            if energi > 0:

                print("\nDu går in i rum", rum)

                slump = random.randint(1, 4)

                if slump == 1:
                    print("Du hittar en skatt!")
                    poang = poang + 15

                elif slump == 2:
                    print("Du träffar på en robot!")
                    energi = energi - 10

                elif slump == 3:
                    print("Du hittar energi!")
                    energi = energi + 10

                    if energi > 100:
                        energi = 100

                else:
                    print("Du hittar 5 extra poäng!")
                    poang = poang + 5

    # =========================
    # VAL 2 - VILA
    # =========================

    elif val == "2":

        print("\nDu vilar och återhämtar dig.")
        energi = energi + 10

        if energi > 100:
            energi = 100

    # =========================
    # VAL 3 - VISA STATUS
    # =========================

    elif val == "3":

        print("\nDin status:")
        print("Namn:", namn)
        print("Energi:", energi)
        print("Poäng:", poang)
        print("Runda:", runda)

    # =========================
    # VAL 4 - AVSLUTA
    # =========================

    elif val == "4":

        print("\nDu avslutade spelet.")
        spelet_pagar = False

    # =========================
    # FELAKTIGT VAL
    # =========================

    else:

        print("\nFel val! Försök igen.")

    # =========================
    # KONTROLLERA VINST
    # =========================

    if poang >= 100 and energi > 0:

        print("\nGRATTIS", namn.upper())
        print("Du har samlat 100 poäng!")
        print("Du flydde från laboratoriet!")
        print("DU VANN!")

        spelet_pagar = False

    # =========================
    # KONTROLLERA FÖRLUST
    # =========================

    elif energi <= 0:

        print("\nDin energi är slut!")
        print("Du kunde inte fly.")
        print("GAME OVER!")

        spelet_pagar = False

    # =========================
    # NÄSTA RUNDA
    # =========================

    if spelet_pagar:
        runda = runda + 1

# =========================
# SPELET ÄR SLUT
# =========================

print("\nTack för att du spelade", namn + "!")
