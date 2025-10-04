# Escritura de Archivo de Texto
# Creamos (o abrimos si ya existe) el archivo "my_notes.txt" en modo escritura ("w")
# El modo "w" sobrescribe el contenido si el archivo ya existe
archivo = open("my_notes.txt", "w")

# Escribimos tres líneas de notas personales
archivo.write("Primera nota: Hoy aprendí a manejar archivos en Python.\n")
archivo.write("Segunda nota: Los métodos write() y readline() son muy útiles.\n")
archivo.write("Tercera nota: Siempre debo cerrar los archivos después de usarlos.\n")

# Cerramos el archivo después de escribir
archivo.close()

# Lectura de Archivo de Texto
# Abrimos el archivo en modo lectura ("r")
archivo = open("my_notes.txt", "r")

# Leemos el contenido línea por línea utilizando readline()
linea = archivo.readline()  # Lee la primera línea
while linea:  # Mientras exista contenido en la línea
    print(linea.strip())  # Imprime la línea sin saltos de línea extra
    linea = archivo.readline()  # Lee la siguiente línea

# Cerramos el archivo después de leer
archivo.close()