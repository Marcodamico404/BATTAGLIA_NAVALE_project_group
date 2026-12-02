import random

STATO_MARE = 0
STATO_BARCA = 1
STATO_COLPITO = -1

def stampa_griglia (griglia):
    intestazione = " "
    for i in range(5):
       intestazione += f" {i}"
    print(intestazione)
    for r in range (5):
        riga = "" 
        for c in range(5):
            riga += str(griglia[r][c]) + ' '
        print(f"{r} {riga}")

def cella_valida(riga, colonna):
    return 0 <= riga <= 4 and 0 <= colonna <= 4

def chiedi_coordinate():
    while True:
        riga = input("Inserisci riga: ")
        colonna = input("Inserisci colonna: ")
        if riga.isdigit() and colonna.isdigit():
            return int(riga), int(colonna)
        else:
            print("Inserisci le coordinate in numeri")

def spara(tiri, mare, riga, colonna, colpi_segno = -1):
    if mare[riga][colonna] == STATO_BARCA:
        if not tiri == None:
            tiri[riga][colonna] = 'X'
        # puntatore :)
        colpi_segno[0] += 1
        if colpi_segno[0] == 3:
            print("\nColpito e affondato!\n")
            esito = False
        elif colpi_segno[0] >= 0:
            print("\nColpito!\n")
            esito = True
    # se entro nella funzione la cella non è già stata colpita, quindi o c'è una barca o c'è il mare
    else:
        if not tiri == None:
            tiri[riga][colonna] = 'O'
        print("\nAcqua\n")
        esito = False
    mare[riga][colonna] = STATO_COLPITO
    return esito

def cella_colpita(griglia, riga, colonna):
    return griglia[riga][colonna] == STATO_COLPITO

NUMERO_NAVI = 3
def genera_navi(griglia, navi = NUMERO_NAVI):
    # generazione centro nave
    riga = 0
    colonna = 0
    while True:
        riga = random.randint(0, 4)
        colonna = random.randint(0, 4)
        if not ((riga == 0 and colonna == 0) or (riga == 4 and colonna == 0) or (riga == 0 and colonna == 4) or (riga == 4 and colonna == 4)):
            break

    # determinazione orientamento nave
    if riga == 0 or riga == 4:
        # orizzontale
        griglia[riga][colonna - 1] = STATO_BARCA
        griglia[riga][colonna] = STATO_BARCA
        griglia[riga][colonna + 1] = STATO_BARCA
    elif colonna == 0 or colonna == 4:
        # verticale
        griglia[riga - 1][colonna] = STATO_BARCA
        griglia[riga][colonna] = STATO_BARCA
        griglia[riga + 1][colonna] = STATO_BARCA
    else:
        # random
        if random.randint(0, 1):
            griglia[riga][colonna - 1] = STATO_BARCA
            griglia[riga][colonna] = STATO_BARCA
            griglia[riga][colonna + 1] = STATO_BARCA
        else:
            griglia[riga - 1][colonna] = STATO_BARCA
            griglia[riga][colonna] = STATO_BARCA
            griglia[riga + 1][colonna] = STATO_BARCA
    
    # while navi > 0:
    #     riga = random.randint(0, 4)
    #     colonna = random.randint(0, 4)
    #     if griglia[riga][colonna] == STATO_MARE:
    #         griglia[riga][colonna] = STATO_BARCA
    #         navi -= 1

def controlla_vittoria(griglia, colpi_sparati):
    somma = 0
    for i in griglia:
        for j in i:
            somma += j

    # 1 * 0 navi + 0 * mare + -1 * colpi = -colpi
    return somma == -colpi_sparati

def crea_griglia_sconfitta(mare):
    mare_sconfitta = []
    for i in mare:
        riga = []
        for j in i:
            riga.append('X' if j == 1 else '~')
        mare_sconfitta.append(riga)
    return mare_sconfitta

def crea_griglia_mare():
    mare = []
    for r in range(5):
        riga=[]
        for c in range(5):
            riga.append(STATO_MARE)
        mare.append(riga)
    return mare

def formatta_griglia(mare):
    mare_formattato = []
    for i in mare:
        riga = []
        for j in i:
            match j:
                case 0:
                    riga.append('~')
                case 1:
                    riga.append('X')
                case -1:
                    riga.append('O')
        mare_formattato.append(riga)
    return mare_formattato

ordine_colpi = [
    # anello 1
    [2, 2],
    # anello 2
    [1, 1],
    [3, 3],
    [1, 3],
    [3, 1],
    # anello 3
    [0, 2],
    [4, 2],
    [2, 0],
    [2, 4],
]

def mira_in_modo_vagamente_intelligente(colpi_sparati, esito, s_i):
    if not esito:
        return ordine_colpi[colpi_sparati][0], ordine_colpi[colpi_sparati][1]
    s_i[0] += 1
    match s_i[0]:
        case 0:
            return max(ordine_colpi[colpi_sparati][0] - 1, 0), ordine_colpi[colpi_sparati][1]
        case 1:
            return min(ordine_colpi[colpi_sparati][0] + 1, 4), ordine_colpi[colpi_sparati][1]
        case 2:
            return ordine_colpi[colpi_sparati][0], max(ordine_colpi[colpi_sparati][1] - 1, 0)
        case 3:
            return ordine_colpi[colpi_sparati][0], min(ordine_colpi[colpi_sparati][1] + 1, 4)
        case 4:
            return max(ordine_colpi[colpi_sparati][0] - 2, 0), ordine_colpi[colpi_sparati][1]
        case 5:
            return min(ordine_colpi[colpi_sparati][0] + 2, 4), ordine_colpi[colpi_sparati][1]
        case 6:
            return ordine_colpi[colpi_sparati][0], max(ordine_colpi[colpi_sparati][1] - 2, 0)
        case 7:
            return ordine_colpi[colpi_sparati][0], min(ordine_colpi[colpi_sparati][1] + 2, 4)

def main():
    tiri = []
    tiri_cpu = []
    for r in range(5):
        riga=[]
        for c in range(5):
            riga.append("~")
        tiri.append(riga)

    mare = crea_griglia_mare()
    mare_cpu = crea_griglia_mare()

    genera_navi(mare)
    genera_navi(mare_cpu)

    mare_sconfitta = crea_griglia_sconfitta(mare)

    # per il giocatore, dopo si tolgono
    colpi_sparati = 0
    colpi_sparati_cpu = 0
    colpi_sparati_cpu_f = 0
    colpi_segno = [0]
    colpi_segno_cpu = [0]

    esito = False
    s_i = [-1]

    while True:
        while True:
            print(f"{'=' * 18}\n TURNO GIOCATORE\n{'=' * 18}\n")
            print("Griglia giocatore: ")
            stampa_griglia(formatta_griglia(mare_cpu))
            print("\nGriglia CPU: ")
            stampa_griglia(tiri)
            # print(f"Colpi rimasti: {10 - colpi_sparati}")
            riga, colonna = chiedi_coordinate()
            if cella_valida(riga, colonna):
                if not cella_colpita(mare, riga, colonna):
                    spara(tiri, mare, riga, colonna, colpi_segno)
                    colpi_sparati += 1

                    if controlla_vittoria(mare, colpi_sparati):
                        print("Vittoria giocatore")
                        print(f"Precisione: {round(3 / colpi_sparati * 100)}%")
                        return
                    # elif colpi_sparati == 10:
                    #     print("Sconfitta!")
                    #     stampa_griglia(mare_sconfitta)
                    #     return

                    break
                else:
                    print("\nCella già colpita. Ritira\n")
            else:
                print("\nCella fuori griglia. Ritira\n")

        while True:
            print(f"{'=' * 18}\n    TURNO CPU\n{'=' * 18}\n")
            riga, colonna = mira_in_modo_vagamente_intelligente(colpi_sparati_cpu_f, esito, s_i)
            if not cella_colpita(mare_cpu, riga, colonna):
                print(f"Riga: {riga}")
                print(f"Colonna: {colonna}")
                esito = spara(None, mare_cpu, riga, colonna, colpi_segno_cpu) or esito

                colpi_sparati_cpu += 1

                if not esito:
                    colpi_sparati_cpu_f = colpi_sparati_cpu

                if controlla_vittoria(mare_cpu, colpi_sparati_cpu):
                    print("Vittoria CPU")
                    return
                break

main()

# specificare se il codice commentato è obsoleto, una distrazione ecc
# tutte le costanti sopra a tutto
# ovvi problemi delle pezze
# nomi costanti es. STATO_BARCA -> FLAG_NAVE
# considerare modalità cheat per velocizzare presentazione
# se una variabile non cambia, tanto vale renderla costante