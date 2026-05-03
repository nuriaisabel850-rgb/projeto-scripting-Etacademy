import requests
from bs4 import BeautifulSoup

# Contexto: Recolha de notícias de portais públicos para monitorização
url = "https://pt.wikipedia.org/wiki/Portal:Atualidades"

def meu_web_scraper():
    print("--- A iniciar Extração de Dados (Web Scraping) ---")
    
    # 1. Aceder à página
    resposta = requests.get(url)
    soup = BeautifulSoup(resposta.text, 'html.parser')
    
    # 2. Extrair informação (títulos de notícias)
    # Procuramos por links dentro de listas de eventos
    noticias = soup.find_all('li')
    
    print("\nÚltimas notícias encontradas na Wikipédia:")
    
    # 3. Organizar os dados e mostrar os primeiros 5
    with open('dados_extraidos.txt', 'w', encoding='utf-8') as f:
        f.write("Relatório de Notícias Extraídas\n\n")
        for item in noticias[10:15]: # Seleciona um intervalo com conteúdo informativo
            texto = item.get_text().strip()
            print(f"- {texto[:80]}...") # Mostra no terminal
            f.write(texto + "\n\n") # Guarda no ficheiro texto
            
    print("\nSucesso! Os dados foram guardados em 'dados_extraidos.txt'.")

if __name__ == "__main__":
    meu_web_scraper()