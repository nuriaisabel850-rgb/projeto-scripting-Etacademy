import requests

def consulta_api():
    print("--- A iniciar Consulta de API (IPMA) ---")
    url = "https://api.ipma.pt/open-data/forecast/meteorology/cities/daily/1130600.json"
    
    # Adicionamos um cabeçalho para o site nos reconhecer como um navegador
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        resposta = requests.get(url, headers=headers)
        resposta.raise_for_status() # Verifica se a ligação correu bem
        
        dados = resposta.json()
        hoje = dados['data'][0]
        
        print(f"\nPrevisão para o Porto (Hoje):")
        print(f"Temperatura Mínima: {hoje['tMin']}°C")
        print(f"Temperatura Máxima: {hoje['tMax']}°C")
        print(f"Probabilidade de Chuva: {hoje['precipitaProb']}%")
        print("\nSucesso! API consultada corretamente.")
        
    except Exception as e:
        print(f"Erro ao consultar a API: {e}")

if __name__ == "__main__":
    consulta_api()