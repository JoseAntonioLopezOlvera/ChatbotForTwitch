import requests
import webbrowser


CLIENT_ID = "ID DE TWITCH" 
CLIENT_SECRET = "SECRET KEY DE TWITCH" 
REDIRECT_URI = "http://localhost:3000"  # Debe coincidir con la URL configurada en tu app Twitch

AUTH_URL = "https://id.twitch.tv/oauth2/authorize"
TOKEN_URL = "https://id.twitch.tv/oauth2/token"

# Scopes para chat bot
SCOPES = [
    "chat:read",
    "chat:edit",
]

def get_auth_url():
    params = {
        "client_id": CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "response_type": "code",
        "scope": " ".join(SCOPES),
        "force_verify": "true",  # Para forzar a que pida login si ya has autorizado antes
    }
    import urllib.parse
    url = AUTH_URL + "?" + urllib.parse.urlencode(params)
    return url

def exchange_code_for_token(code: str):
    data = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "code": code,
        "grant_type": "authorization_code",
        "redirect_uri": REDIRECT_URI,
    }
    response = requests.post(TOKEN_URL, data=data)
    return response.json()

if __name__ == "__main__":
    print("1) Abre esta URL en el navegador y autoriza el acceso:")
    auth_url = get_auth_url()
    print(auth_url)

    # Opcional: abrir automáticamente en navegador (quita si no quieres)
    webbrowser.open(auth_url)

    code = input("2) Después de autorizar, pega aquí el código que te redirigió Twitch (el parámetro 'code' en la URL): ")

    token_data = exchange_code_for_token(code)

    if "access_token" in token_data:
        print("Token de acceso obtenido:")
        print("Access Token:", token_data["access_token"])
        print("Refresh Token:", token_data.get("refresh_token"))
        print("Scopes:", token_data.get("scope"))
        print("\nGuarda este token. Para usarlo con el bot, debes añadir 'oauth:' delante.")
        print(f"Token para usar con bot: oauth:{token_data['access_token']}")
    else:
        print("Error al obtener token:")
        print(token_data)












