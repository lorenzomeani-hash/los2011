# scrivere un programma che chiede in ingresso un numero naturale e stampa a video se è pari o dispari
numero=int(input("inserisci un numero Naturale:"))
resto=numero%2
if resto==0:
    print("il numero",numero,"è PARI")
else:
    print("il numero",numero,"è DISPARI")    
          