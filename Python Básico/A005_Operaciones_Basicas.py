# --- Variables iniciales del barista ---
ventas_dia = 15.5
clientes = 10
calidad = 8
reseñas = 20
tasa_crecimiento = 2.2

# --- Operaciones ---
#   SUMA
combo_simple = ventas_dia + calidad
print("Los puntos de combo son:", combo_simple)

#   RESTA
diferencia = ventas_dia - calidad
print("Los puntos de diferencia son:", diferencia)

#   MULTIPLICACION
ataque_especial = clientes * tasa_crecimiento
print("Los puntos del pedido especial son:", ataque_especial)

#   DIVISION
reaccion_publico = reseñas / ventas_dia
print("Los puntos de la reaccion del publico son:", reaccion_publico)

#   MODULO
residuo_agilidad = clientes % tasa_crecimiento
print("Los puntos de residuo de clientes son:", residuo_agilidad)

#   POTENCIA
tecnica_aerea = calidad ** tasa_crecimiento
print("Los puntos de tu calidad area son:", tecnica_aerea)

#   OPERACIÓN COMPLEJA
puntaje_final = (ventas_dia + clientes ** tasa_crecimiento) - (calidad // tasa_crecimiento) + reseñas
print("Tu puntaje final como barista es: ", puntaje_final)