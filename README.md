# Web Scraping em Python - Books to Scrape

Este projeto foi desenvolvido **apenas como método de estudo** para praticar técnicas de **web scraping** em Python.  
O site utilizado foi o [Books to Scrape](https://books.toscrape.com/), criado especificamente para fins de aprendizado.

## Tecnologias utilizadas
- **Python 3**
- **Requests** → para realizar as requisições HTTP
- **BeautifulSoup (bs4)** → para extrair dados do HTML
- **JSON** → para salvar os dados em formato estruturado
- **CSV** → para exportar os dados em formato de planilha

## O que o código faz
1. Percorre as páginas do site (limitadas a 3 no exemplo).
2. Coleta informações de cada livro:
   - **Título**
   - **Preço em libras**
   - **Conversão para reais** (usando uma cotação fixa definida no código)
   - **Situação de estoque**
3. Exibe os dados no console.
4. Armazena todos os livros em uma lista de dicionários.
5. Exporta os resultados em dois formatos:
   - **JSON** (`livros.json`)
   - **CSV** (`livros.csv`), com colunas separadas por `;` para abrir corretamente no Excel.

## Estrutura dos dados
Exemplo de saída em JSON:

```json
[
  {
    "titulo": "A Light in the Attic",
    "preco_libra": 51.77,
    "preco_real": 352.55,
    "estoque": "In stock"
  },
  {
    "titulo": "Tipping the Velvet",
    "preco_libra": 53.74,
    "preco_real": 365.96,
    "estoque": "In stock"
  }
]
