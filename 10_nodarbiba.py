# Izveidojat divus mainīgos - svars un distance
svars = 10
distance = 10.0
# Uzrakstāt divas funkcijas kas pielieto šos mainīgos - 
#            aprēķināt piegādi un izvadīt piegādes tipu

# Aprēķināt piegādi izvada piegādes cenu, kas tiek aprēķināti šādi - 
# Svars līdz 2kg - EUR3
# Svars no 2 līdz 5kg - EUR5
# Svars > 5kg - EUR8
# Tad pievieno EUR0.10 par katru kilometru
def aprekinat_piegades_cenu(svars, distance):
    rezultats = 0
    if svars > 0 and svars <= 2:
        rezultats = 3
    elif svars > 2 and svars <= 5:
        rezultats = 5
    else:
        rezultats = 8
    return rezultats + (distance * 0.10)

# Piegādes tips izvada 
# 'Vietējā' ja distance < 10km
# 'Reģionālā' ja distance ir 10-50km
# 'Gara distance' ja distance >50km
def distances_tips(distance):
    if distance <= 10:
        print('Vietējā')
    elif distance > 10 and distance <= 50:
        print('Reģionālā')
    else:
        print('Gara distance')

# Izsaucat šīs funkcijas ar testa datiem.
print(aprekinat_piegades_cenu(svars, distance))
distances_tips(distance)

saraksts = [ "vērtības1", "vērtība2" ]
print(saraksts[0])

# Vārdnīcas
# Datu tips, kas glabā datus 'atslēga->vērtība' formātā, kur
# atslēga norāda uz kādu noteiktu vērtību (līdzīgi kā sarakstiem)
# indeksi norāda uz noteiktu vērtību pēc kārtas sarakstos.
mainīgā_atslēga = "atsl"
mainīgā_vērtība = "vērt"
vārdnīca = {
    "atslēga": "vērtība",
    0: "pirmais skaitlis",
    1: "otrais skaitlis",
    True: False,
    mainīgā_atslēga: mainīgā_vērtība
}
# Piekļūšana vārdnīcas vērtībām
print(vārdnīca["atslēga"])
print(vārdnīca[0])
print(vārdnīca[True])
print(vārdnīca)

# Piemērs:
lietotajs1 = {
    "Lietotājvārds": "Jānis",
    "Parole": "Parole"
}
lietotajs2 = {
    "Lietotājvārds": "Peteris",
    "Parole": "12345"
}
datubāze = [ lietotajs1, lietotajs2 ]

piemera_vardnica = { "Eksistējoša_atslēga": "vērtība" }
# Piekļūšana vērtībām - tā pat kā sarakstu vērtībām,
# bet indeksu vietā mums ir atslēgas - pašu izdomātas vērtības
# gan skaitliskas, gan teksta, kas norāda uz noteiktu vērtību vārdnīcā
# Vērtību pievienošana
# 1. Variants - līdzīgs kā .append() sarakstiem - update() funkcija
# Ļauj pievienot vairākas vērtības vienlaicīgi, eksistējošās atslēgas tiks
# pārrakstītas. Praktiski - apvieno vairākas vārdnīcas.
piemera_vardnica.update({"jauna_atslēga":"vērtība", # pievieno jaunu atslēgu
                         "Eksistējoša_atslēga": "pārrakstīta vērtība"})
print(piemera_vardnica)
# 2. variants - uzstādīt tiešu vērtību
piemera_vardnica["Eksistējoša_atslēga"] = "Atkal pārrakstīta vērtība"
piemera_vardnica["tiesa_pievienosana"] = "Cita jauna vērtība"
print(piemera_vardnica)
# Vērtību dzēšana
# 1. Variants - līdzīgi kā sarakstiem .pop() - tā pati .pop() funkcija, bet
# pieņem atslēgu
piemera_vardnica.pop("Eksistējoša_atslēga")
print(piemera_vardnica)
# 2. Variants - atslēgvārds 'del'
del piemera_vardnica["tiesa_pievienosana"]
print(piemera_vardnica)

# Piekļūšana vārdnīcām sarakstu formā (pārsvārā izmanto piekļūstot ciklos)
piemera_vardnica = {
    0: "Vērt",
    "atsl": 'Cita vērt',
    "123": 'kaut kas', # Uzmanīgi ar datu tipiem - var būt atslēgas kas vizuāli izskatās vienādas
    123: 'Cits kaut kas'
}
# 1. Piekļūšana atslēgu-vērtību pāriem - funkcija .items()
for atsl, vert in piemera_vardnica.items():
    print(f"Atslēga: {atsl}, Vērtība: {vert}")
# 2. Piekļūšana atslēgām - .keys() funkcija
for atsl in piemera_vardnica.keys():
    print(f"Atslēga: {atsl}")
# 3. Piekļūšana vērtībām - .values() funkcija
for val in piemera_vardnica.values():
    print(f"Vērtība: {val}")

# Piemērs: Dota vārdnīca ar vērtībām
vārdnīca = {
    0: 10,
    2: 24,
    3: 44,
    "teksts": 88
}
# Izvadīt visas vērtības * 2
for val in vārdnīca.values():
    print(val * 2)

# Uzdevums:
# Ir dots kods, kas ģenerē sarakstu ar 20 vērtībām
# Atslēgas ir skaitļi no 0 līdz 19, vērtības ir nejauši skaitļi
import random
vardnica = {}
for iii in range(0,20):
    vardnica[iii] = random.randint(1, 1000)
print(vardnica)
# Uzdevums: Izdzēst katru otro atslēgu-vērt. pāri no vārdnīcas
# Lai iegūtu saraksta lielumu, var izmantot len() funkciju
for iii in range(0, len(vardnica)):
    if iii % 2 == 0:
        del vardnica[iii]
print(vardnica)

# Uzdevums: Dots saraksts ar vārdnīcām
automašīnas = [ 
    {"modelis": "Audi A4", "ātrums": 240},
    {"modelis": "Toyota Corolla", "ātrums": 180},
    {"modelis": "Tesla Model 3", "ātrums": 200}
]
# Uzrakstīt programmu, kas izvada automašīnas kuru ātrums ir > 200km/h
for auto in automašīnas:
    if auto["ātrums"] > 200:
        print(f"Automašīna: {auto['modelis']}")