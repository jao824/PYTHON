# ARASAKA_SYSTEMS - Central de Automação e Tarefas v1.0

Painel de automação modular e gerenciamento de tarefas desenvolvido em Python para otimização de sistemas, organização de arquivos e controle operacional.

---

## 🚀 Arquitetura do Projeto

O projeto utiliza uma estrutura modular robusta, separando a interface de controle do usuário (`main.py`) dos scripts de execução individuais localizados na pasta `core/`:

```text
Centro de Automação/
│
├── core/
│   ├── __init__.py
│   ├── organizador.py
│   └── otimizador.py
│
├── .gitignore
├── main.py
├── readme.md
└── system.log

🛠️ Módulos Disponíveis (core/)
organizador.py: Varre diretórios alvo (como a pasta Downloads) e categoriza automaticamente os arquivos por extensão (Imagens, Documentos, Vídeos, Códigos, Compactados), evitando conflitos de nomenclatura.

otimizador.py: Gerencia serviços nativos do Windows voltados para telemetria e diagnósticos (como o DiagTrack), aplicando diretivas de performance com verificação de privilégios de Administrador.

📋 Pré-requisitos
Python 3.8 ou superior instalado.

Sistema operacional Windows (para os recursos de gerenciamento de serviços via subprocess).

Privilégios de Administrador (necessários para a execução bem-sucedida das rotinas de otimização do sistema).

⚙️ Como Executar
Abra o terminal integrado na raiz do projeto (Centro de Automação).

Execute o script principal de controle:

Bash
python main.py
Utilize o painel interativo no terminal para selecionar o comando desejado.

📊 Sistema de Logs
Todas as operações executadas pelo painel são registradas em tempo real no arquivo system.log, garantindo rastreabilidade, registro de status (INFO, SUCESSO, ERRO) e timestamps precisos de cada ação.