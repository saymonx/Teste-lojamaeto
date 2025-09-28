# LojaMaeto Scraper

Aplicação simples em Python para buscar produtos no site [Loja Maeto](https://www.lojamaeto.com), extrair informações e salvar em um banco SQLite3.

## Passo a passo

1. **Clone este repositório**

```bash
git clone <seu-repo>
cd <seu-repo>
```

2. **Crie um ambiente virtual e ative**

```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate # Linux/Mac
```

3. **Instale as dependências**

```bash
pip install requests beautifulsoup4
```

4. **Crie o banco de dados**

```bash
python create_database.py
```

5. **Execute a busca de produtos**

```bash
python scraper.py
```

Digite o termo de busca e os produtos serão salvos/atualizados no banco `products.db`.

## Observações

- O arquivo `products.db` não está no repositório (veja `.gitignore`).
- A chave primária do banco é o **SKU** (cada produto é único).
- Caso o produto já exista, ele é **atualizado** com os novos dados.
