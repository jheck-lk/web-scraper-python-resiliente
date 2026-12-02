# Web scraper resiliente

Bot em Python que coleta frases, autores e tags do site de treino
[Quotes to Scrape](https://quotes.toscrape.com) e salva tudo em JSON.
O foco é continuar funcionando quando algo dá errado: se uma página falha,
o erro vai para o log e o bot segue para a próxima.

## O que ele faz

- **Percorre as páginas** do site uma por uma e para sozinho quando não acha mais dados.
- **Trata erros** de conexão, tempo esgotado, SSL e HTTP sem derrubar a execução.
- **Registra tudo** em `execution.log` e mostra o andamento no terminal.
- **Espera um tempo aleatório** entre páginas e varia o User-Agent, para não sobrecarregar o site.
- **Exporta** o resultado em `quotes_results.json`.

## Como rodar

```bash
git clone https://github.com/jheck-lk/web-scraper-python-resiliente.git
cd web-scraper-python-resiliente
pip install -r requirements.txt
python bot_quotes.py
```

Por padrão ele lê até 5 páginas. Para mudar, altere `bot.run(max_pages=5)` no fim do `bot_quotes.py`.

## Como está organizado

Todo o bot está na classe `QuoteBot`, em `bot_quotes.py`:

| Método | Para que serve |
|---|---|
| `fetch_page` | Baixa uma página e trata os erros de rede |
| `parse_data` | Tira frase, autor e tags do HTML com BeautifulSoup |
| `run` | Percorre as páginas, junta os dados e grava o JSON |

## Licença

MIT. Veja [LICENSE](LICENSE).
