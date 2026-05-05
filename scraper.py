import requests
from bs4 import BeautifulSoup
import time
import logging
import json
import random

# 1. Configuração de Logging Profissional
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler("scraper_errors.log"), # Salva erros em arquivo
        logging.StreamHandler() # Mostra no terminal
    ]
)

class ScraperPortfolio:
    def __init__(self):
        self.base_url = "https://quotes.toscrape.com"
        self.session = requests.Session()
        # Lista de User-Agents para evitar bloqueios simples
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36",
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
        ]

    def get_headers(self):
        return {"User-Agent": random.choice(self.user_agents)}

    def fetch_page(self, url):
        """Realiza a requisição com tratamento de erros e SSL."""
        try:
            # verify=True é o padrão, mas em casos de erro de SSL local, 
            # lidamos com a exceção de forma graciosa.
            response = self.session.get(
                url, 
                headers=self.get_headers(), 
                timeout=15
            )
            response.raise_for_status()
            return response.text
        except requests.exceptions.SSLError as e:
            logging.error(f"Erro de SSL (Certificado/Handshake): {e}")
        except requests.exceptions.HTTPError as e:
            logging.error(f"Erro HTTP: {e}")
        except Exception as e:
            logging.error(f"Erro inesperado: {e}")
        return None

    def parse_quotes(self, html):
        """Extrai os dados da página."""
        if not html:
            return []
        
        soup = BeautifulSoup(html, 'html.parser')
        quotes_data = []
        quote_elements = soup.select('.quote')

        for el in quote_elements:
            try:
                text = el.select_one('.text').get_text(strip=True)
                author = el.select_one('.author').get_text(strip=True)
                tags = [tag.get_text(strip=True) for tag in el.select('.tag')]
                
                quotes_data.append({
                    "texto": text,
                    "autor": author,
                    "tags": tags
                })
            except AttributeError:
                continue
                
        return quotes_data

    def run(self, num_pages=3):
        """Executa o fluxo completo e salva os dados."""
        all_results = []
        
        for page in range(1, num_pages + 1):
            logging.info(f"Processando página {page}...")
            url = f"{self.base_url}/page/{page}/"
            
            html = self.fetch_page(url)
            data = self.parse_quotes(html)
            
            if not data:
                logging.warning(f"Fim de conteúdo ou erro na página {page}.")
                break
                
            all_results.extend(data)
            time.sleep(random.uniform(1, 3)) # Delay aleatório para parecer humano

        self.save_data(all_results)

    def save_data(self, data):
        """Salva o resultado em JSON."""
        filename = "resultado_scraping.json"
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
            logging.info(f"Sucesso! {len(data)} itens salvos em {filename}")
        except IOError as e:
            logging.error(f"Erro ao salvar arquivo: {e}")

if __name__ == "__main__":
    scraper = ScraperPortfolio()
    scraper.run(num_pages=5)