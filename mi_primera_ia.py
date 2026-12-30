precio_2025 = int(input("Ingresa el precio del 2025: "))
precio_2026 = int(input("Ingresa el precio del 2026: "))

aumento_anual = precio_2026 - precio_2025
prediccion_2027 = precio_2026 + aumento_anual

print("Analizando datos historicos...")
print("El aumento detectado por anio es de:", aumento_anual, "dolares.")
print("Prediccion de la IA para el 2027:", prediccion_2027, "dolares.")

if aumento_anual > 100:
    print("CONSEJO DE IA: Compra ya! El precio esta subiendo muy rapido.")
else:
    print("CONSEJO DE IA: Podes esperar tranquilo, el precio esta estable.")
