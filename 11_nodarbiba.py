# Uzdevums: Izveidot programmu, kurā lietotājs vārdnīcā ievada sekojošos datus: Cilvēka vārds, uzvārds, vecums un dzīvesvieta
vardnica = {}
# Tiešā piešķiršana
vardnica["vārds"] = input("Vārds: ")
# Update
vardnica.update({"Uzvārds": input("Uzvārds: ")})
# Saglabājat mainīgajā, ieliekat mainīgo vārdnīcā
vecums = int(input("Vecums: "))
vardnica["vecums"] = vecums
# Tiešā piešķiršana
vardnica["dzīvesvieta"] = input("Dzīvesvieta: ")
# ================================
# Uzdevums: dota vārdnīca dict1
dict1 = {
    1: 100,
    2: 232,
    3: 577,
    4: 975,
    6: 499
}
# Izvadāt atslēgas kurām vērtība ir > 500
for atsl, vert in dict1.items():
    if vert > 500:
        print(atsl)
# ================================
# Uzdevums: dota vārdnīca produkti
produkti = {
    "Ābols": 0.7,
    "Maize": 1.6,
    "Kafija": 4.5,
    "Piens": 1.2,
    "Siers": 3.4
}
# Atrodat un izvadat dārgāko produktu vārdnīcā
liel_atsl = ""
liel_vert = 0.0
for atsl, vert in produkti.items():
    if vert > liel_vert:
        liel_vert = vert
        liel_atsl = atsl
print(liel_atsl)
# ================================
# Uzdevums: Apvienojat divas vārdnīcas
cilv_info = {
    "Vārds": "Jānis",
    "Vecums": 18
}
cilv_atz = {
    "Matemātika": 8,
    "Fizika": 7,
    "Programmēšana": 4
}
# 1. update()
cilv_info.update(cilv_atz)
# 2. manuāla apvienošana
for key, val in cilv_atz:
    cilv_info[key] = val
# Uzdevums: Izdzēst lietotāja ievadītu atslēgvārdu no cilv_info vārdnīcas
ievade = input("Atslēga: ")
if ievade in cilv_info: # Pārbauda, vai ievade eksistē kā atslēga iekš cilv_info
    del cilv_info[ievade]
    # cilv_info.pop(ievade)
else:
    print("Atslēga neeksistē")
print(cilv_info)
# ================================
# Dots saraksts ar vārdnīcām produkti
produkti = [
    {"nosaukums": "Ābols", "cena": 0.7, "daudzums": 20},
    {"nosaukums": "Piens", "cena": 1.5, "daudzums": 8},
    {"nosaukums": "Maize", "cena": 1.3, "daudzums": 12},
    {"nosaukums": "Siers", "cena": 3.4, "daudzums": 5},
]
# 1. Izvadāt informāciju par produktiem sekojošā formātā
# "Ābols maksā 0.7, pieejami 20 gab"
for produkts in produkti:
    print(f"{produkts['nosaukums']} maksā {produkts['cena']}, pieejami {produkts['daudzums']} gab.")
# 2. Izdzēšat no saraksta produktus, kur daudzums > 10
for produkts in produkti:
    if produkts["daudzums"] > 10:
        produkti.pop(produkts)