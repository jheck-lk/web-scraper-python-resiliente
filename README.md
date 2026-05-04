# 🕸️ Web Scraper Resiliente com Python

Este é um sistema de Web Scraping desenvolvido para extração de dados de forma robusta e profissional, focado em tratamento de erros e resiliência de rede.

## 🚀 Funcionalidades
- **Tratamento de Exceções:** Lida com erros de conexão (Timeout, SSL, HTTP) sem interromper a execução.
- **Paginação Automática:** Percorre múltiplas páginas de conteúdo.
- **Respeito ao Servidor (Politeness):** Implementação de delays aleatórios para evitar sobrecarga no servidor alvo.
- **Identificação Dinâmica:** Rotação de User-Agents para reduzir o risco de bloqueios.
- **Exportação de Dados:** Gera automaticamente um arquivo `resultado_scraping.json` com as informações capturadas.

## 🛠️ Tecnologias Utilizadas
- [Python 3](https://www.python.org/)
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) (Parsing de HTML)
- [Requests](https://requests.readthedocs.io/) (Requisições HTTP)
