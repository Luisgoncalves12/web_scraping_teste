import requests
from bs4 import BeautifulSoup
import json
import csv

pagina = 1
cotacao_libra = 6.81
todos_livros = []

while True:
    url = f"https://books.toscrape.com/catalogue/page-{pagina}.html"
    try:
        resposta = requests.get(url, timeout=10)
    except requests.exceptions.RequestException as e:
        print("Erro na requisição:", e)
        break

    if resposta.status_code != 200:
        break

    soup = BeautifulSoup(resposta.text, "html.parser")
    livros = soup.find_all("article", class_="product_pod")

    print(f"\nPágina {pagina}")
    print("=" * 60)

    for livro in livros:
        titulo = livro.find("h3").find("a")["title"]

        preco = livro.find("p", class_="price_color").text
        preco = preco.replace("Â", "").replace("£", "").replace(",", ".")
        preco = float(preco)

        preco_real = round(preco * cotacao_libra, 2)
        estoque = livro.find("p", class_="instock availability").text.strip()
        estoque = " ".join(estoque.split())

        print(f"Título : {titulo}")
        print(f"Preço  : £{preco:.2f}")
        print(f"Em real: R$ {preco_real:.2f}")
        print(f"Estoque: {estoque}")
        print("-" * 60)

        dados = {
            "titulo": titulo,
            "preco_libra": preco,
            "preco_real": preco_real,
            "estoque": estoque
        }
        todos_livros.append(dados)

    pagina += 1
    if pagina > 3:
        break

object_json = json.dumps(todos_livros, ensure_ascii=False, indent=4)

with open("livros.json", "w", encoding="utf-8") as f:
    f.write(object_json)

import csv

with open("livros.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo, delimiter=";")

    escritor.writerow(["titulo", "preco_libra", "preco_real", "estoque"])

    for livro in todos_livros:
        escritor.writerow([
            livro["titulo"],
            livro["preco_libra"],
            livro["preco_real"],
            livro["estoque"]
        ])
