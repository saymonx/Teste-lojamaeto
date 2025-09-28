# LojaMaeto

Extrair informações e salvar em um banco SQLite3.

1. **Clonar este repositório**

```bash
git clone <seu-repo>
cd <seu-repo>
```

2. **Criar um ambiente virtual e ativar**

```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate # Linux/Mac
```

3. **Instalar bibliotecas**

```bash
pip install requests beautifulsoup4
```

4. **Criar o banco de dados**

```bash
python create_database.py
```

5. **Executar a busca de produtos**

```bash
python scraper.py
```

Digite o termo de busca e os produtos serão salvos ou atualizados no banco `products.db`.
