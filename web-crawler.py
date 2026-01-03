import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import sys

def validate_url(url):
    url = url.strip() 
    if not url.startswith(("http://", "https://")):
        return f"http://{url}" # Adiciona http se o usuário esqueceu // # Added http if the user forgot
    return url

def extract_links(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    found = set()
    
    for tag in soup.find_all("a", href=True):
        link = tag["href"]
        full_url = urljoin(base_url, link)
        full_url = full_url.split("#")[0]
        found.add(full_url)
    return found

if __name__ == "__main__":
    print("-" * 40)
    print("🕷️  WEB CRAWLER DINÂMICO  🕷️")
    print("-" * 40)
    
    user_url = input("Digite a URL alvo (ex: site.com): ")
    target_url = validate_url(user_url)
    # Extrai o domínio principal (ex: google.com) para não sair dele // # Extracts the main domain to ensure the crawler stays within it.
    target_domain = urlparse(target_url).netloc
    
    urls_to_visit = [target_url]
    visited_urls = set()
    
    print(f"\n[*] Iniciando varredura em: {target_url}")
    print(f"[*] Focando no domínio: {target_domain}\n")
    
    try:
        while urls_to_visit:
      
            current_url = urls_to_visit.pop(0)
            
            if current_url in visited_urls:
                continue
                
            print(f"[+] Visitando: {current_url}")
            
            try:
                # User-Agent para não ser bloqueado // # User-Agent to avoid being blocked by basic security filters
                headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
                response = requests.get(current_url, headers=headers, timeout=5)
                
                if "text/html" not in response.headers.get("Content-Type", ""):
                    continue
                    
                visited_urls.add(current_url)
                
                links_on_page = extract_links(response.text, current_url)
                
                for link in links_on_page:
                    # Só adiciona na fila se o link pertencer ao MESMO domínio // # Only add to the queue if the link belongs to the SAME domain.
                    if target_domain in link:
                        if link not in visited_urls and link not in urls_to_visit:
                            urls_to_visit.append(link)
                            
            except KeyboardInterrupt:
                raise 
            except Exception as e:
                print(f"    [!] Erro ao ler {current_url}: {e}")
                
    except KeyboardInterrupt:
        print("\n\n[!] Interrompido pelo usuário.")
    
    print("-" * 40)
    print(f"Fim! Total de links encontrados: {len(visited_urls)}")
    print("-" * 40)