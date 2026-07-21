import shutil
from pathlib import Path
from datetime import datetime

def executar_backup_real():
    # Define origens comuns de projetos/documentos e um destino de backup seguro
    origens = [
        Path.home() / "Documents" / "Projetos"
    ]
    
    # Destino padrao de backup no diretorio do usuario
    destino_base = Path.home() / "Backup_Centralizado"
    timestamp_pasta = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    destino_final = destino_base / f"Backup_{timestamp_pasta}"
    
    destino_final.mkdir(parents=True, exist_ok=True)
    
    sucessos = 0
    for origem in origens:
        if origem.exists():
            nome_pasta = origem.name
            destino_pasta = destino_final / nome_pasta
            print(f"[INFO] Copiando {origem} para {destino_pasta}...")
            try:
                shutil.copytree(origem, destino_pasta, dirs_exist_ok=True)
                sucessos += 1
            except Exception as e:
                print(f"[ERRO] Falha ao copiar {origem}: {e}")
        else:
            print(f"[AVISO] Diretorio de origem nao encontrado: {origem}")
            
    print(f"[SUCESSO] Rotina de backup finalizada. Destino: {destino_final}")

if __name__ == "__main__":
    executar_backup_real()