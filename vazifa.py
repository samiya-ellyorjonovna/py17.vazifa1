def tezlikni_hisobla(masofa, vaqt):
    return masofa / vaqt
masofa = float(input("Masofa(metr): "))
vaqt = float(input("Vaqt(sekund): "))
tezlik = tezlikni_hisobla(masofa, vaqt)
print(f"Tezlik: {tezlik} m/s")