#definimos los conjuntos a y b
a = {1,2,3,4,5,6}
b = {5,3,9,7,1,15}

#mostramos a los conjuuntos
print (f"El primer conjunto contiene los elementos {a}")
print (f"El segundo conjunto contiene a los elementos {b}")

#operamos la unión de los conjuntos
union_conjuntos = a | b
print (f"La unión de ambos conjuntos es {union_conjuntos}") 

#operamos la intersección de los conjuntos
interseccion_conjuntos = a & b
print (f"La intersección de ambos conjuntos es {interseccion_conjuntos}")

#operamos la diferencia entre a y b y luego a la inversa
diferencia1 = a - b
diferencia2 = b - a
print (f"La diferencia entre a y b es {diferencia1}")
print (f"La diferencia entre b y a es {diferencia2}")

#definimos un tercer conjunto c
c = {1,2,3}
print (f"El conjunto c contiene los elementos {c}")

#verificamos si c es un subconjunto de a, de b, de ambos o de ninguno
if c.issubset(a) and c.issubset(b):
    print("El conjunto c es un subconjunto de a y de b.")
elif c.issubset(a):
    print("El conjunto c es un subconjunto de a, pero no de b.")
elif c.issubset(b):
    print("El conjunto c es un subconjunto de b, pero no de a.")
else:
    print("El conjunto c no es un subconjunto de a ni de b.")
    
#verificamos la cantidad de elementos de a, b y c
elementos_a = len (a)
elementos_b = len (b)
elementos_c = len (c)

print (f"El conjunto a contiene {elementos_a} elementos")
print (f"El conjunto b contiene {elementos_b} elementos")
print (f"el conjunto c contiene {elementos_c} elementos")