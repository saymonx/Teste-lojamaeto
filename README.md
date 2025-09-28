# LojaMaeto

Extrair informações e salvar em um banco SQLite3.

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
