import math
import random

CONFIG = {
    "seme": 42,
    "simulazioni": 4,
    "colture": {
        "grano": {
            "ettari": 50,
            "resa": (5, 8),
            "sequenza": ["raccolta"]
        },
        "mais": {
            "ettari": 30,
            "resa": (6, 10),
            "sequenza": ["raccolta"]
        },
        "olive": {
            "ettari": 20,
            "resa": (3, 6),
            "sequenza": ["raccolta", "trasformazione"]
        }
    },
    "capacita": {
        "raccolta": 25,
        "trasformazione": 15
    },
    "risorse": {
        "squadre": 2,
        "linee": 1
    },
    "meteo": {
        "probabilita": 0.20,
        "ritardo": 1.50
    },
    "ordine_fifo": ["grano", "mais", "olive"]
}


def valida_config():
    if CONFIG["risorse"]["squadre"] < 1:
        raise ValueError("Serve almeno una squadra di raccolta.")
    if CONFIG["risorse"]["linee"] < 1:
        raise ValueError("Serve almeno una linea di trasformazione.")
    if min(CONFIG["capacita"].values()) <= 0:
        raise ValueError("Le capacità devono essere positive.")
    if set(CONFIG["ordine_fifo"]) != set(CONFIG["colture"]):
        raise ValueError(
            "L'ordine FIFO deve contenere tutte le colture."
        )


def genera_produzioni():
    produzioni = {}

    for nome, dati in CONFIG["colture"].items():
        resa = random.uniform(*dati["resa"])

        produzioni[nome] = {
            "resa": resa,
            "quantita": resa * dati["ettari"]
        }

    return produzioni


def calcola_durata(quantita, fase):
    durata = quantita / CONFIG["capacita"][fase]
    maltempo = False

    if (
        fase == "raccolta"
        and random.random() < CONFIG["meteo"]["probabilita"]
    ):
        durata *= CONFIG["meteo"]["ritardo"]
        maltempo = True

    return math.ceil(durata), maltempo


def pianifica_raccolte(produzioni):
    disponibilita = [0] * CONFIG["risorse"]["squadre"]
    attivita = []

    for coltura in CONFIG["ordine_fifo"]:
        durata, maltempo = calcola_durata(
            produzioni[coltura]["quantita"],
            "raccolta"
        )

        squadra = min(
            range(len(disponibilita)),
            key=lambda i: (disponibilita[i], i)
        )

        inizio = disponibilita[squadra]
        fine = inizio + durata
        disponibilita[squadra] = fine

        attivita.append({
            "coltura": coltura,
            "fase": "raccolta",
            "risorsa": f"Squadra {squadra + 1}",
            "inizio": inizio,
            "fine": fine,
            "durata": durata,
            "maltempo": maltempo
        })

    return attivita


def pianifica_trasformazioni(produzioni, raccolte):
    disponibilita = [0] * CONFIG["risorse"]["linee"]

    fine_raccolta = {
        attivita["coltura"]: attivita["fine"]
        for attivita in raccolte
    }

    trasformazioni = []

    for coltura in CONFIG["ordine_fifo"]:
        sequenza = CONFIG["colture"][coltura]["sequenza"]

        if "trasformazione" not in sequenza:
            continue

        durata, _ = calcola_durata(
            produzioni[coltura]["quantita"],
            "trasformazione"
        )

        linea = min(
            range(len(disponibilita)),
            key=lambda i: (disponibilita[i], i)
        )

        inizio = max(
            fine_raccolta[coltura],
            disponibilita[linea]
        )

        fine = inizio + durata
        disponibilita[linea] = fine

        trasformazioni.append({
            "coltura": coltura,
            "fase": "trasformazione",
            "risorsa": f"Linea {linea + 1}",
            "inizio": inizio,
            "fine": fine,
            "durata": durata,
            "maltempo": False
        })

    return trasformazioni


def esegui_simulazione():
    produzioni = genera_produzioni()
    raccolte = pianifica_raccolte(produzioni)

    trasformazioni = pianifica_trasformazioni(
        produzioni,
        raccolte
    )

    attivita = raccolte + trasformazioni

    tempo_totale = max(
        attivita_corrente["fine"]
        for attivita_corrente in attivita
    )

    return produzioni, attivita, tempo_totale


def stampa_report(
    numero,
    produzioni,
    attivita,
    tempo_totale
):
    print("\n" + "=" * 78)
    print(f"SCENARIO {numero}")

    print(
        f"Squadre di raccolta: "
        f"{CONFIG['risorse']['squadre']} | "
        f"Criterio: FIFO"
    )

    print("=" * 78)

    for coltura in CONFIG["ordine_fifo"]:
        dati = produzioni[coltura]

        print(
            f"\n{coltura.upper()} | "
            f"Resa: {dati['resa']:.2f} t/ha | "
            f"Quantità: {dati['quantita']:.2f} t"
        )

        for fase in attivita:
            if fase["coltura"] != coltura:
                continue

            meteo = (
                " | maltempo"
                if fase["maltempo"]
                else ""
            )

            print(
                f"  {fase['fase'].capitalize():15} | "
                f"{fase['risorsa']:10} | "
                f"inizio {fase['inizio']:2} | "
                f"fine {fase['fine']:2} | "
                f"durata {fase['durata']:2} gg"
                f"{meteo}"
            )

    print(
        f"\nTEMPO COMPLESSIVO DEL LOTTO: "
        f"{tempo_totale} giorni"
    )


def main():
    valida_config()
    random.seed(CONFIG["seme"])

    for numero in range(
        1,
        CONFIG["simulazioni"] + 1
    ):
        dati = esegui_simulazione()
        stampa_report(numero, *dati)


if __name__ == "__main__":
    main()