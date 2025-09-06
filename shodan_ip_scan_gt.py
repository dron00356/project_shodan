#importante instalar shodan desde la terminal --- pip install shodan
import shodan
from collections import Counter #contar elementos, por su clave en el diccionario

#datos como estudiantes 
carnet = "1990-20-8041"
nombre = "Alvaro Ronaldo Vásquez Oxcal"
curso = "Seguridad y Auditoria de Sistemas"
seccion = "B"

#api key generada por shodan, create count 
API_KEY = "ZvGfwo1Itkv84uURs6iT9c3Cl1VFSytz"

# Inicializar cliente de Shodan
api = shodan.Shodan(API_KEY)

#crar filtro para la busqueda en especifica
filtro = 'city:"Chimaltenango" country:"GT"'

try:
    #Realiar busqueda 
    resultados = api.search(filtro, limit=10) #en funcion del filtro, y el liminte de busquedas

    # Lista para almacenar IPs y puertos
    ip_list = []
    puerto_list = []

    print(f"\nResultados de la búsqueda en Shodan para: {filtro}\n")
    
    for resultado in resultados['matches']:
        ip = resultado['ip_str']
        puerto = resultado['port']
        ip_list.append(ip) #agrega nuevo elemento
        puerto_list.append(puerto) #agrega nuevo elemento
        
        print(f"IP: {ip} | Puerto: {puerto} | Hostname: {resultado.get('hostnames', 'N/A')} | Sistema: {resultado.get('os', 'N/A')}")

    # Resumen 
    total_ips = len(set(ip_list)) #lista que contiene todas ips agregadas .append
    total_puertos = Counter(puerto_list) #cuenta y desglosa los resultados obtenidos

    #imprimir resultados obtenidos de manera detallada y ordenada
    print("\n" + "-"*50)
    print("Resumen de resultados")
    print("-"*50)
    print(f"Número de carnet: {carnet}")
    print(f"Nombre completo: {nombre}")
    print(f"Curso: {curso}")
    print(f"Sección: {seccion}\n")
    print(f"Total de direcciones IP identificadas: {total_ips}")
    print("Total de IPs por puerto abierto:")
    for puerto, count in total_puertos.items(): #almacena cada puerto como una clave 
        print(f"Puerto {puerto}: {count} IP(s)")

#error al no obtener el resultado
except shodan.APIError as e:
    print(f"Error al conectarse a Shodan: {e}")