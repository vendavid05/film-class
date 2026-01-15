from Filmes import Film

def sorokba():
    f = open('film.txt','r', encoding='utf-8')
    f.readline()
    sorok = f.readlines()
    f.close()
    return sorok


def objektum_lista(sorok: list[str]) -> list[Film]:
    filmek = []
    for i in range(len(sorok)):
        # sorok[i] = sorok[i].strip()
        ny_lista = sorok[i].split(";")
        film = Film(ny_lista[0], ny_lista[1], ny_lista[2], ny_lista[3], ny_lista[4])
        filmek.append(film)
    return filmek


def legrovidebb_cim(filmek: list[Film]) -> str:
    minimum_index = 0
    for i in range(1, len(filmek)):
        if filmek[i].perc < filmek[minimum_index].perc:
            minimum_index = i
    return filmek[minimum_index].cim


def hossz_minimum_db(filmek: list[Film], hossz: int) -> int:
    db = 0
    for i in range(len(filmek)):
        if filmek[i].perc >= hossz:
            db += 1
    return db


def film_ajanlo(filmek: list[Film]) -> list[str]:
    film_cimek = []
    szinesz = input("Színész neve: ")
    for i in range(len(filmek)):
        if filmek[i].foszereplo == szinesz:
            film_cimek.append(filmek[i].cim)
    return film_cimek


def teljes():
    sorok = sorokba()
    # print(sorok)
    filmek = objektum_lista(sorok)
    print(f"Az adatsorok hossza: {len(filmek)} db.")
    print(f"A legrövidebb film címe: {legrovidebb_cim(filmek)}")
    hossz = 110
    print(f"A legalább {hossz} perces filmek száma: {hossz_minimum_db(filmek, hossz)}")
    film_cimek = film_ajanlo(filmek)
    if film_cimek:
        print(f"Ezekben a filmekben szerepelt a színész: {film_cimek}")
    else:
        print(f"Nem főszereplő ezekben a filmekben a színész.")