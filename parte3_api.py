import requests

def consulta_api():
    print("--- A iniciar Consulta de API (Open-Meteo) ---")
    
    # Coordenadas do Porto: latitude 41.15, longitude -8.61
    url = "https://api.open-meteo.com/v1/forecast?latitude=41.15&longitude=-8.61&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max&timezone=auto"
    
    try:
        resposta = requests.get(url)
        resposta.raise_for_status()
        
        dados = resposta.json()
        diario = dados['daily']
        
        print(f"\nPrevisão para o Porto (Hoje):")
        print(f"Temperatura Mínima: {diario['temperature_2m_min'][0]}°C")
        print(f"Temperatura Máxima: {diario['temperature_2m_max'][0]}°C")
        print(f"Probabilidade de Chuva: {diario['precipitation_probability_max'][0]}%")
        print("\nSucesso! API consultada corretamente.")
        
    except Exception as e:
        print(f"Erro ao consultar a API: {e}")

if __name__ == "__main__":
    consulta_api()