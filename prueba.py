import shodan

API_KEY = "ZvGfwo1Itkv84uURs6iT9c3Cl1VFSytz"
api = shodan.Shodan(API_KEY)

try:
    info = api.info()  # mostrar la informacion de la cuenta 
    print("API Key válida. Límite de consultas:", info['scan_credits'])
except shodan.APIError as e:
    print("Error:", e)
