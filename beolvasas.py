from film import Film

def beolvasas():
    f = open("film.txt","r",encoding="utf-8")
    f.readline()
    sorok = f.readlines()
    f.close()
    return sorok


def objektum_lista(sorok):
    filmek = []
    i = 0 
    while i < len(sorok):
        sor = sorok[i].strip()
        lista = sor.split(";")
        obj=Film(lista[0],lista[1],lista[2],lista[3],lista[4])
        filmek.append(obj)
        i += 1
    return filmek
def legrovidebb_film(filmek):
    min_hely=0
    min_ertek=10000
    
    i = 0

    while i < len(filmek):
        if  filmek[i].perc < min_ertek:
            min_hely = i
            min_ertek = filmek[i].perc
        i += 1
    return min_hely

def szaztiz(filmek):
    nagyobb = []
    i = 0
    while i < len(filmek):
        if filmek[i].perc > 110:
            nagyobb.append(filmek[i])
        i += 1
    return nagyobb

