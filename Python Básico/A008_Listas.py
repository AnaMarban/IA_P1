baristaes1 = ["Mr Iguana", "La Parka", "Místico", "Kemonito"]
print(baristaes1)

baristaes1.append("Dominik Mysterio") #añade al final otro elemento a la lista
print(baristaes1)

baristaes1.insert(0,"Pagano") #inserta un valor a la lista en el indice que quiera
print(baristaes1)

baristaes2 = ["Rey Mysterio", "Alberto del Rio", "Jhon Cena", "Kemonito"]
baristaes1.extend(baristaes2) #combina las listas
print(baristaes1)

baristaes1.pop() #elimina el ultimo valor de la lista
print(baristaes1)

baristaes1.pop(3) #elimina el valor de la lista en el indice que quiera
print(baristaes1)

baristaes1.remove("Dominik Mysterio") #remueve lo puesto entre parentesis de la lista
print(baristaes1)

barista = baristaes1.index("Mistico") #estrae el valor indicado de la lista
print(barista)

coincidencias = baristaes1.count()
print("Hay" + coincidencias + "en los barista")
