nume = input("Care este numele si prenumele tau?")
lista_nume = ["Uncu Ilie"]
if nume in lista_nume:
    print("Esti in lista")
else:
    print("Numele nu este in lista")

varsta = int(input("Cati ani ai?"))
if varsta >= 18 :
    print("Esti adult")
else:
    print("Esti minor")

nota = int(input("Ce nota ai?"))

if nota >= 5:
    print("Nu ai restanta")
else:
    print("Ai restanta")