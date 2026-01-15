import beolvasas
from film import Film


list=beolvasas.beolvasas()
list2=beolvasas.objektum_lista(list)
min_index=beolvasas.legrovidebb_film(list2)

print(list2[min_index].cim)

nagyobb = beolvasas.szaztiz(list2)
print(nagyobb)