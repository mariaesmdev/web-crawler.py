<div align="center">

# 🕷️ Web Link Crawler

**A Python tool for mapping website links / Ferramenta Python para mapeamento de links em sites**

[🇺🇸 English](#-english) | [🇧🇷 Português](#-português)

</div>

---

## 🇺🇸 English

### 📋 About the Project
**Web Link Crawler** is a Python script designed for **web reconnaissance**. Unlike a directory fuzzer (which guesses names), this tool acts like a "spider": it visits a website, extracts all links from the HTML, and follows them recursively to map the entire structure of the target domain.

This tool was developed as part of my Cybersecurity studies at **SOLYD Offensive Security**, aiming to understand how search engines and vulnerability scanners explore web applications.

### 🚀 Key Features
* **Dynamic Input:** The user can input any target URL at runtime.
* **Scope Constraint:** The crawler intelligently locks onto the target domain (e.g., if targeting `site.com`, it ignores external links like `facebook.com` to prevent going out of scope).
* **Smart Parsing:** Automatically handles relative links (e.g., `/login`) and fixes broken URLs.
* **User-Agent Spoofing:** Simulates a real browser to bypass basic bot detection.
* **File Filtering:** Ignores non-HTML files (like PDFs or images) to ensure stability.

### 🛠️ Installation & Usage

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/mariaesmdev/web-crawler.git
    cd web-crawler
    ```

2.  **Install dependencies:**
    *(Note: This tool requires BeautifulSoup4 to parse HTML)*
    ```bash
    pip install requests beautifulsoup4
    ```

3.  **Run the script:**
    ```bash
    python web_crawler.py
    ```

4.  **How it works:**
    * Enter the target URL when prompted (e.g., `test.com`).
    * The script will map and display all internal links found.

### ⚠️ Disclaimer
This tool is intended for **educational purposes** and **authorized security testing** only. The author is not responsible for any misuse or damage caused by this program.

---

## 🇧🇷 Português

### 📋 Sobre o Projeto
**Web Link Crawler** é um script em Python desenvolvido para **reconhecimento web**. Diferente de um fuzzer de diretórios (que adivinha nomes), esta ferramenta age como uma "aranha": ela visita um site, extrai todos os links do HTML e os segue recursivamente para mapear toda a estrutura do domínio alvo.

Esta ferramenta foi desenvolvida como parte dos meus estudos de Segurança da Informação na **SOLYD Offensive Security**, com o objetivo de entender como mecanismos de busca e scanners de vulnerabilidade exploram aplicações web.

### 🚀 Funcionalidades
* **Entrada Dinâmica:** O usuário pode digitar qualquer URL alvo na hora da execução.
* **Trava de Escopo (Scope Constraint):** O crawler trava inteligentemente no domínio alvo (ex: se o alvo é `site.com`, ele ignora links externos como `facebook.com` para não sair do escopo).
* **Parsing Inteligente:** Lida automaticamente com links relativos (ex: `/login`) e corrige URLs incompletas.
* **User-Agent Spoofing:** Simula um navegador real para evitar bloqueios simples anti-bot.
* **Filtro de Arquivos:** Ignora arquivos que não sejam HTML (como PDFs ou imagens) para garantir a estabilidade.

### 🛠️ Instalação e Uso

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/mariaesmdev/web-crawler.git
    cd web-crawler
    ```

2.  **Instale as dependências:**
    *(Nota: Esta ferramenta requer o BeautifulSoup4 para ler o HTML)*
    ```bash
    pip install requests beautifulsoup4
    ```

3.  **Execute o script:**
    ```bash
    python web_crawler.py
    ```

4.  **Como funciona:**
    * Digite a URL alvo quando solicitado (ex: `teste.com`).
    * O script irá mapear e exibir todos os links internos encontrados.

### ⚠️ Aviso Legal
Esta ferramenta foi desenvolvida apenas para **fins educacionais** e **testes de segurança autorizados**. O autor não se responsabiliza pelo mau uso ou danos causados por este programa.

---

<div align="center">
    Made with 💻 and ☕ by <b>Maria Eduarda Machado</b>
</div>
