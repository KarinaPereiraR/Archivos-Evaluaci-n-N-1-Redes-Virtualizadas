#Karina

import json

# Abrir el archivo y guardarlo en la variable json_file
with open('myfile.json', 'r') as json_file:
    # Cargar el archivo JSON en un string/objeto dict llamado ourjson
    ourjson = json.load(json_file)

# Extraer e imprimir los valores solicitados
token = ourjson.get('access_token')
tiempo_caducidad = ourjson.get('expires_in')

print("\n--- Informacion del Token Extraido---")
print(f"Token: {token}")
print(f"Tiempo restante antes de caducar: {tiempo_caducidad} segundos")  

