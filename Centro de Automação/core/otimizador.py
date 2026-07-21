import subprocess
import ctypes

def verificar_admin():
    """Verifica se o script esta rodando com privilegios de Administrador."""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        return False

def aplicar_otimizacoes():
    if not verificar_admin():
        print("\n[ERRO] Este modulo precisa de privilegios de Administrador!")
        print("[DICA] Feche o VS Code e abra-o novamente como Administrador antes de rodar o painel.")
        return

    print("\n[INFO] Iniciando rotina de otimizacao e ajuste de servicos...")
    
    servicos_alvo = [
        "DiagTrack",       # Connected User Experiences and Telemetry
        "dmwappushservice" # WAP Push Message Routing Service
    ]
    
    for servico in servicos_alvo:
        print(f"[INFO] Processando servico: {servico}...")
        
        cmd_parar = f"net stop {servico}"
        cmd_desativar = f"sc config {servico} start= disabled"
        
        resultado_parar = subprocess.run(cmd_parar, capture_output=True, text=True, shell=True)
        if resultado_parar.returncode == 0:
            print(f"  -> Servico {servico} interrompido com sucesso.")
        else:
            print(f"  -> Servico {servico} ja estava parado ou nao encontrado.")
            
        resultado_desativar = subprocess.run(cmd_desativar, capture_output=True, text=True, shell=True)
        if resultado_desativar.returncode == 0:
            print(f"  -> Servico {servico} configurado como desativado.")
        else:
            print(f"  -> Nao foi possivel alterar o tipo de inicializacao de {servico}.")

    print("\n[SUCESSO] Otimizacoes de servicos aplicadas com exito!")

if __name__ == "__main__":
    aplicar_otimizacoes()