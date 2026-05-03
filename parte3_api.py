import requests

# Contexto: Consulta meteorológica para o Porto via API do IPMA
def consulta_api():
    print("--- A iniciar Consulta de API (IPMA) ---")
    url = "https://api.ipma.pt/open-data/forecast/meteorology/cities/daily/1130600.json"
    
    resposta = requests.get(url)
    dados = resposta.json() # Processar JSON[cite: 1]
    
    hoje = dados['data'][0]
    print(f"\nPrevisão para o Porto:")
    print(f"Temperatura Mínima: {hoje['tMin']}°C")
    print(f"Temperatura Máxima: {hoje['tMax']}°C")
    print(f"Probabilidade de Chuva: {hoje['precipitaProb']}%")

if __name__ == "__main__":
    consulta_api()