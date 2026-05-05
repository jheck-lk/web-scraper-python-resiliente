import requests
from bs4 import BeautifulSoup
import time
import json
import random
import logging

# Configuração de Logging - Mostra profissionalismo no portfólio
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler("execution.log"), # Grava o histórico num ficheiro
        logging.StreamHandler()              # Mostra no terminal
    ]
)

class QuoteBot:
    """
    Bot especializado em extração de dados com foco em resiliência.
    Inclui tratamento de erros de conexão, SSL e variação de User-Agent.
    """
    def __init__(self):
        self.base_url = "https://quotes.toscrape.com"
        self.session = requests.Session()
        self.user_agents = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/119.0.0.0",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Safari/13.1.2",
            "Mozilla/5.0 (X11; Linux x86_64) Firefox/118.0"
        ]

    def _get_headers(self):
        return {"User-Agent": random.choice(self.user_agents)}

    def fetch_page(self, page_num):
        url = f"{self.base_url}/page/{page_num}/"
        try:
            response = self.session.get(url, headers=self._get_headers(), timeout=15)
            response.raise_for_status()
            return response.text
        except Exception as e:
            logging.error(f"Falha ao aceder à página {page_num}: {e}")
            return None

    def parse_data(self, html):
        if not html: return []
        soup = BeautifulSoup(html, 'html.parser')
        data = []
        for quote in soup.select('.quote'):
            try:
                data.append({
                    "texto": quote.select_one('.text').get_text(strip=True),
                    "autor": quote.select_one('.author').get_text(strip=True),
                    "tags": [t.get_text(strip=True) for t in quote.select('.tag')]
                })
            except AttributeError:
                continue
        return data

    def run(self, max_pages=3):
        logging.info("Iniciando execução do Bot...")
        all_data = []
        for p in range(1, max_pages + 1):
            logging.info(f"Processando página {p}...")
            html = self.fetch_page(p)
            items = self.parse_data(html)
            
            if not items:
                logging.warning(f"Sem dados na página {p}. Interrompendo...")
                break
                
            all_data.extend(items)
            time.sleep(random.uniform(1, 3)) # Simula comportamento humano

        with open("quotes_results.json", "w", encoding="utf-8") as f:
            json.dump(all_data, f, ensure_ascii=False, indent=4)
        logging.info(f"Bot finalizado. {len(all_data)} citações extraídas.")

if __name__ == "__main__":
    bot = QuoteBot()
    bot.run(max_pages=5)