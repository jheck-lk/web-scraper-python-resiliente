# 🤖 Resilient Web Scraper Bot

Este bot foi desenvolvido para demonstrar técnicas avançadas de Web Scraping e automação em Python. O foco principal é a **resiliência** e o **tratamento de erros estruturado**.

## 🎯 Objetivo
Extrair citações, autores e tags do portal 'Quotes to Scrape', lidando com paginação automática e exportação de dados para JSON.

## 🛠️ Arquitetura do Bot
- **Tratamento de Exceções Hierárquico:** O bot captura erros de SSL, Timeout e HTTP sem interromper o fluxo das páginas seguintes.
- **Sistema de Logging:** Gera um ficheiro `execution.log` para auditoria técnica.
- **Evasão de Bloqueios:** Utiliza rotação de `User-Agents` e intervalos aleatórios (*random delay*) para evitar deteção de bots.
- **POO (Programação Orientada a Objetos):** Código modularizado para facilitar a manutenção e escalabilidade.

## 📦 Estrutura de Ficheiros
- `bot_quotes.py`: O núcleo do sistema.
- `execution.log`: Registo de todas as atividades e erros.
- `quotes_results.json`: O output final dos dados extraídos.
- `requirements.txt`: Dependências necessárias.

## 🚀 Como Executar
1. Instale as bibliotecas: `pip install -r requirements.txt`
2. Execute o bot: `python bot_quotes.py`