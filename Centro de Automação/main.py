import sys
from pathlib import Path
from datetime import datetime

# Adiciona a pasta core ao caminho do Python
CORE_PATH = Path(__file__).parent / "core"
sys.path.append(str(CORE_PATH))

# Importacoes dos modulos reais da pasta core
try:
    from organizador import organize as rodar_organizador
except ImportError:
    rodar_organizador = None

try:
    from backup import executar_backup_real as rodar_backup
except ImportError:
    rodar_backup = None

try:
    from otimizadorSistema import aplicar_otimizacoes as rodar_otimizador
except ImportError:
    rodar_otimizador = None

try:
    from restauradorSistema import restaurar_sistema as rodar_restaurador
except ImportError:
    rodar_restaurador = None

LOG_FILE = Path(__file__).parent / "system.log"

def registrar_log(mensagem, tipo="INFO"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_linha = f"[{timestamp}] [{tipo}] {mensagem}\n"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_linha)

def exibir_banner():
    print("=" * 60)
    print(" ARASAKA_SYSTEMS - CENTRAL DE AUTOMACAO E TAREFAS v1.0")
    print("=" * 60)

def menu_principal():
    while True:
        exibir_banner()
        print("\n[1] Executar Varredura e Organizacao de Arquivos")
        print("[2] Iniciar Backup Centralizado de Emergencia")
        print("[3] Aplicar Otimizacoes de Servicos do Sistema")
        print("[4] Reverter Configuracoes para o Padrao")
        print("[0] Desligar Sistema / Sair")
        
        opcao = input("\nSelecione uma opcao do sistema: ").strip()
        
        if opcao == "1":
            print("\n[INFO] Acionando o modulo de organizacao de arquivos...")
            registrar_log("Iniciada a organizacao de arquivos.")
            try:
                if rodar_organizador:
                    rodar_organizador()
                    print("\n[SUCESSO] Organizacao concluida.")
                    registrar_log("Organizacao de arquivos concluida com sucesso.", "SUCESSO")
                else:
                    print("\n[ERRO] Modulo 'organizador.py' nao encontrado na pasta core.")
            except Exception as e:
                print(f"\n[ERRO] Falha critica na execucao: {e}")
                registrar_log(f"Erro no organizador: {e}", "ERRO")
            input("\nPressione Enter para voltar ao menu...")
            
        elif opcao == "2":
            print("\n[INFO] Inicializando rotina de backup centralizado...")
            registrar_log("Iniciado o backup centralizado.")
            try:
                if rodar_backup:
                    rodar_backup()
                    print("\n[SUCESSO] Backup finalizado.")
                    registrar_log("Backup concluido com sucesso.", "SUCESSO")
                else:
                    print("\n[ERRO] Modulo 'backup.py' nao encontrado na pasta core.")
            except Exception as e:
                print(f"\n[ERRO] Falha critica na execucao: {e}")
                registrar_log(f"Erro no backup: {e}", "ERRO")
            input("\nPressione Enter para voltar ao menu...")
            
        elif opcao == "3":
            print("\n[INFO] Aplicando diretivas de performance e servicos...")
            registrar_log("Iniciada a otimizacao do sistema.")
            try:
                if rodar_otimizador:
                    rodar_otimizador()
                    print("\n[SUCESSO] Otimizacoes aplicadas.")
                    registrar_log("Otimizacao aplicada com sucesso.", "SUCESSO")
                else:
                    print("\n[ERRO] Modulo de otimizacao nao encontrado na pasta core.")
            except Exception as e:
                print(f"\n[ERRO] Falha critica na execucao: {e}")
                registrar_log(f"Erro na otimizacao: {e}", "ERRO")
            input("\nPressione Enter para voltar ao menu...")
            
        elif opcao == "4":
            print("\n[INFO] Revertendo alteracoes para o padrao de fabrica...")
            registrar_log("Iniciada a restauracao do sistema.")
            try:
                if rodar_restaurador:
                    rodar_restaurador()
                    print("\n[SUCESSO] Sistema restaurado.")
                    registrar_log("Restauracao concluida com sucesso.", "SUCESSO")
                else:
                    print("\n[ERRO] Modulo de restauracao nao encontrado na pasta core.")
            except Exception as e:
                print(f"\n[ERRO] Falha critica na execucao: {e}")
                registrar_log(f"Erro na restauracao: {e}", "ERRO")
            input("\nPressione Enter para voltar ao menu...")
            
        elif opcao == "0":
            print("\nEncerrando o sistema de automacao. Ate logo!")
            registrar_log("Sistema encerrado pelo usuario.")
            break
        else:
            print("\n[ERRO] Opcao invalida! Escolha um comando valido do painel.")
            input("\nPressione Enter para tentar novamente...")

if __name__ == "__main__":
    registrar_log("Sistema de automacao inicializado.")
    menu_principal()