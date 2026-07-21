import shutil
from pathlib import Path

# Dicionario de extensoes para mapear as categorias
MAPEAMENTO_EXTENSOES = {
    "Imagens": [".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"],
    "Documentos": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Codigos": [".py", ".js", ".html", ".css", ".cpp", ".java", ".json", ".sql"],
    "Compactados": [".zip", ".rar", ".7z", ".tar", ".gz"]
}

def organize():
    # Define a pasta Downloads do usuario atual como alvo padrao
    pasta_alvo = Path.home() / "Downloads"
    
    if not pasta_alvo.exists():
        print(f"[AVISO] Pasta alvo nao encontrada: {pasta_alvo}")
        return

    print(f"[INFO] Varrendo e organizando: {pasta_alvo}")
    
    arquivos_movidos = 0
    
    for item in pasta_alvo.iterdir():
        if item.is_file():
            extensao = item.suffix.lower()
            categoria_encontrada = "Outros"
            
            # Descobre a categoria baseada na extensao
            for categoria, extensoes in MAPEAMENTO_EXTENSOES.items():
                if extensao in extensoes:
                    categoria_encontrada = categoria
                    break
            
            # Cria a pasta da categoria se nao existir
            pasta_categoria = pasta_alvo / categoria_encontrada
            pasta_categoria.mkdir(exist_ok=True)
            
            # Evita conflito de nomes se o arquivo ja existir no destino
            destino = pasta_categoria / item.name
            contador = 1
            while destino.exists():
                nome_base = item.stem
                destino = pasta_categoria / f"{nome_base}_{contador}{extensao}"
                contador += 1
                
            # Move o arquivo
            shutil.move(str(item), str(destino))
            arquivos_movidos += 1
            
    print(f"[SUCESSO] Organizacao finalizada! Total de arquivos movidos: {arquivos_movidos}")

if __name__ == "__main__":
    organize()