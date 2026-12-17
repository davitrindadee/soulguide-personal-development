# 🌱 SoulGuide AI

**Transformando objetivos de desenvolvimento pessoal em ações práticas e evolução contínua.**

O **SoulGuide AI** é uma aplicação desenvolvida como solução para a **SoulUp**, com o objetivo de organizar e acompanhar jornadas de desenvolvimento pessoal por meio do gerenciamento de usuários, missões, ações e pontuações.

A aplicação permite transformar objetivos em atividades práticas, acompanhar o progresso individual e apresentar sugestões que auxiliam o usuário em sua jornada de evolução.

---

## 📌 Sobre o projeto

O SoulGuide AI foi desenvolvido com Python, utilizando uma estrutura modular para organizar as funcionalidades e facilitar a manutenção e evolução do sistema.

A solução centraliza informações relacionadas ao desenvolvimento pessoal, permitindo o gerenciamento integrado de diferentes etapas da jornada do usuário.

## 🚀 Funcionalidades

- **Gerenciamento de usuários:** cadastro, consulta, atualização e exclusão de usuários.
- **Gerenciamento de missões:** criação, consulta e organização de missões.
- **Gerenciamento de ações:** registro e acompanhamento das ações realizadas.
- **Sistema de pontuação:** registro e consulta de pontos associados à evolução dos usuários.
- **Sistema de sugestões:** apresentação de sugestões para orientar as próximas etapas da jornada.

## 🔄 Fluxo de funcionamento

O sistema organiza as informações em um fluxo integrado:

```text
          USUÁRIO
             |
             v
          MISSÕES
             |
             v
           AÇÕES
             |
             v
         PONTUAÇÃO
             |
             v
         SUGESTÕES
             |
             v
          EVOLUÇÃO
```

Cada etapa contribui para estruturar o acompanhamento da jornada de desenvolvimento pessoal.

## 🛠️ Tecnologias e conceitos utilizados

| Tecnologia / Conceito | Aplicação |
|---|---|
| Python 3 | Linguagem principal |
| Modularização | Organização do código em módulos |
| Funções | Reutilização e separação de responsabilidades |
| Estruturas condicionais | Controle das regras de negócio |
| Estruturas de repetição | Processamento e navegação pelos menus |
| Listas | Organização e manipulação de dados |
| Tratamento de exceções | Tratamento de situações inesperadas |

## 📂 Estrutura do projeto

```text
SoulGuide-AI/
│
├── main.py
├── usuarios.py
├── missoes.py
├── acoes.py
├── pontuacao.py
├── sugestoes.py
└── README.md
```

### Organização dos módulos

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Ponto de entrada e menu principal da aplicação |
| `usuarios.py` | Operações de gerenciamento de usuários |
| `missoes.py` | Gerenciamento das missões |
| `acoes.py` | Registro e consulta de ações |
| `pontuacao.py` | Controle e acompanhamento da pontuação |
| `sugestoes.py` | Apresentação de sugestões ao usuário |

## 💻 Demonstração

A aplicação possui uma interface interativa executada pelo terminal, permitindo acessar as funcionalidades por meio de um menu principal.

```text
╔══════════════════════════════════════╗
║             SOULGUIDE AI             ║
╠══════════════════════════════════════╣
║  1 - Gerenciar Usuários              ║
║  2 - Gerenciar Missões               ║
║  3 - Gerenciar Ações                 ║
║  4 - Gerenciar Pontuação             ║
║  5 - Mostrar Sugestões               ║
║  0 - Sair                            ║
╚══════════════════════════════════════╝
```

## ⚙️ Como executar o projeto

### Pré-requisitos

- Python 3.x instalado.
- Git instalado para clonar o repositório.

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Acessar a pasta

```bash
cd SoulGuide-AI
```

### 3. Executar a aplicação

```bash
python main.py
```

Após a execução, o menu principal será apresentado no terminal.

## 🔮 Melhorias futuras

O projeto possui possibilidades de evolução, incluindo:

- Implementação de persistência de dados.
- Integração com bancos de dados relacionais.
- Desenvolvimento de uma API REST.
- Aprimoramento do mecanismo de sugestões.
- Implementação de interface gráfica.
- Criação de dashboards para acompanhamento de progresso.
- Personalização da experiência dos usuários.

## 🏢 Sobre a SoulUp

O SoulGuide AI foi desenvolvido como uma solução para a **SoulUp**, utilizando tecnologia para estruturar e apoiar experiências de desenvolvimento pessoal.

---

<div align="center">

**SoulGuide AI | SoulUp**

*Pequenas ações. Grandes evoluções.*

Desenvolvido por **Davi Trindade Ribeiro**

</div>
