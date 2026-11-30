import random

# Ordlista med 10 olika ord
ordlista = [
    "SLÄKTNING",
    "SKIDÅKNING",
    "PROGRAMMERING",
    "DATORSKÄRM",
    "CYKELSTÄLL",
    "HÖSTLOV",
    "JORDGUBBE",
    "CHOKLAD",
    "PANNKAKA",
    "SOMMARLOV"
    "FORTNITE"
    "PYTHON"]

spela_igen = "j"

while spela_igen == "j":
    ordet = random.choice(ordlista)
    fel_kvar = 10
    alla_gissningar = ""
    felgissningar = ""
    
    print(f"du ska gissa ett ord, bokstav för bokstav, på {len(ordet)} bokstäver")
    
    while True:
        gissing = input("ange en gissing -> ").strip()
        if len(gissing) != 1:
            print("Ogiltig gissing")
        elif not gissing.isalpha():
            print("ogiltigt tecken")
        elif gissing.upper() in alla_gissningar:
            print("denna bokstav har du redan gissat på")
        else:
            gissing = gissing.upper()
            alla_gissningar += gissing
            
            if gissing not in ordet:
                fel_kvar -= 1
                felgissningar += gissing
            if fel_kvar > 0:
                print(f"du har {fel_kvar} st. felgissningar kvar.")
            
            print(f"Felgissingar: {felgissningar}")
            
            visat_ord = ""
            for bokstav in ordet:
                if bokstav in alla_gissningar:
                    visat_ord += bokstav
                else:
                    visat_ord += "*"
                    
            print(visat_ord)
            print()
            
            if "*" not in visat_ord:
                print("du överlevde!")
                break
            elif fel_kvar == 0:
                print("du förlorade :-(")
                print(f"det korrekta ordet var:{ordet}")
                break
            
    spela_igen = input("vill du spela en till omgång (j/n) -> ").strip().lower()
        
print("programmet avslutades normalt")
            
            
            
            
            
            
            
            