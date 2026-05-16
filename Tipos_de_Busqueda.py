import time
#Lista del 1 al 1 Millon
lista=list(range(1,1000001))

#Pedimos al lector ingresar un numero
numero=int(input("Ingresa un numero del 1 al 1.000.000"))

#Busqueda secuencial
def busqueda_secuencial(lista, objetivo):
    #iniciamos un contador para ver la cantidad de revisiones
    pasos=0

    #recorremos la lista
    for elemento in lista:
        pasos += 1

        if elemento == objetivo:
            return pasos

# Busqueda binaria

def busqueda_binaria(lista, objetivo):
    pasos = 0
    izquierda = 0
    derecha = len(lista) - 1 # El índice del último elemento
    
# Verificamos que el elemento este dentro del rango 
    while izquierda <= derecha:
        pasos += 1
        
        # Calculamos el índice de la mitad exacta
        medio = (izquierda + derecha) // 2 
        
        # Si encontramos el número en la mitad, terminamos
        if lista[medio] == objetivo:
            return pasos
            
        # Si el número del medio es menor al que buscamos, 
        # ignoramos la mitad izquierda
        elif lista[medio] < objetivo:
            izquierda = medio + 1
            
        # Si el número del medio es mayor al que buscamos,
        # ignoramos la mitad derecha
        else:
            derecha = medio - 1
            
    return -1
#LLamamos a la funcionprint("\nBuscando y cronometrando...")

# --- Cronometramos la Secuencial ---
inicio_sec = time.perf_counter() # Iniciamos cronómetro
pasos_sec = busqueda_secuencial(lista, numero)
fin_sec = time.perf_counter() # Detenemos cronómetro
tiempo_sec = fin_sec - inicio_sec # Calculamos la diferencia

# --- Cronometramos la Binaria ---
inicio_bin = time.perf_counter() # Iniciamos cronómetro
pasos_bin = busqueda_binaria(lista, numero)
fin_bin = time.perf_counter() #  Detenemos cronómetro
tiempo_bin = fin_bin - inicio_bin # Calculamos la diferencia

# ==========================================
# Imprimimos los Resultados
# ==========================================
# Usamos {:.6f} para mostrar el tiempo con 6 decimales, ya que es súper rápido
print(f"\n Resultados para encontrar el número {numero}:")

print("\n🔸 BÚSQUEDA SECUENCIAL:")
print(f"Pasos tomados: {pasos_sec}")
print(f"Tiempo total:  {tiempo_sec:.6f} segundos")

print("\n🔹 BÚSQUEDA BINARIA:")
print(f"Pasos tomados: {pasos_bin}")
print(f"Tiempo total:  {tiempo_bin:.6f} segundos")

