#1. Skapa din första funktion som kan plussa två tal och returnera svar med return-kommandot
#2. Gör en def-funktion som skriver ut ditt namn
#3. Skapa ett program som tar emot namn och lägger i lista - använd funktioner för lägg till, ta bort och ändra namn (OBS! inga print eller input i funktioner)
#4. Koda en miniräknare (med fyra räknesätt) så den använder en funktion som gör alla sorts beräkningar och ger tillbaka svar med return
#5. ÖVERKURS: gör en funktion som tar emot oändligt många namn som argument och skriver ut dem i en numrerad lista


import os
import time

def calc(x, y, op):
    
    if op == "+":
        return x + y
    
    if op == "-":
        return x - y
    
    if op == "*":
        return x * y
    
    if op == "/":
        return x / y


def input_your_name():
    name = input("Skriv ditt namn: ")
    if name == "":
        return "(Anonym användare)"
    else:
        return name
    
os.system('cls')
name = input_your_name()
print(f"Välkommen tillbaka {name}!\n\n")


while True:

    x = int(input("Ange x: "))

    y = int(input("Ange y: "))

    op = input("Räkna (+,-,*, /): ")
    if op == "": exit()

    result = calc(x, y, op)
    print(result)
    time.sleep(2)

    print("Vill du lösa ett till tal?")
    redo = input("(j)a / (n)ej: ")
    
    #Extra (inte klart)
    if redo == "J".lower or redo == "Ja".lower:
        continue
        
    elif redo == "N".lower or redo == "Nej".lower:
        print("Fattar, hejdå!")
        time.sleep(2)
        os.system('cls')
        break




# Kodblock --- Högst upp - som görs endast när de blir kallade
# import os

# accounts = [
#     (Username = "Philip Urhammar", 
#      Password = "1000")
# ]

# print("Vill du logga in på nätverket")

# logIn = input("(J)a / (N)ej: ")

# if logIn.lower("J"):
#     print("Vad heter du")
#     username = input("Username: ")














