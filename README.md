# Sistema de Atendimento por Senha Eletrônica (SASE)

## 1. Sobre o projeto

O Sistema de Atendimento por Senha Eletrônica (SASE) é um projeto desenvolvido para a disciplina de Sistemas Distribuídos, com o objetivo de simular o funcionamento de um sistema de gerenciamento de filas de atendimento.

O sistema permite a emissão de senhas, o gerenciamento das filas e a chamada das senhas para atendimento, com atualização das informações em um terminal de visualização.

A comunicação entre os módulos é realizada por meio de sockets TCP, utilizando mensagens no formato JSON.

## 2. Funcionalidades

O sistema possui quatro módulos principais:

- **Servidor (`servidor.py`):** responsável por gerenciar as filas, armazenar as senhas recebidas, controlar a ordem de atendimento e enviar as chamadas aos terminais conectados.
- **Terminal de Senhas (`terminal_senhas.py`):** permite a emissão de senhas normais (N) e prioritárias (P), cada uma com sua própria sequência numérica.
- **Terminal de Atendimento (`terminal_atendimento.py`):** solicita ao servidor a próxima senha disponível e apresenta a senha chamada.
- **Terminal de Visualização (`terminal_visualizacao.py`):** recebe e exibe as senhas chamadas pelo terminal de atendimento.

O sistema também implementa uma regra de prioridade: a cada duas senhas normais atendidas, uma senha prioritária é chamada, caso exista alguma aguardando na fila.

## 3. Tecnologias utilizadas

- **Python:** linguagem utilizada no desenvolvimento do sistema.
- **Sockets TCP:** utilizados para estabelecer a comunicação entre os módulos.
- **JSON:** formato utilizado para a troca de mensagens entre cliente e servidor.
- **Threading:** permite o tratamento de conexões simultâneas.
- **Deque:** estrutura utilizada para organizar as filas de atendimento.
- **Datetime:** utilizado para registrar o horário de recebimento das senhas.

## 4. Estrutura do projeto

```text
projeto_sase/
│
├── servidor.py
├── terminal_senhas.py
├── terminal_atendimento.py
├── terminal_visualizacao.py
├── README.md
└── .gitignore
```

## 5. Como executar o projeto

### Pré-requisitos

- Python instalado no computador.
- Editor de código ou terminal para executar os arquivos.

### Passo 1 – Abrir a pasta do projeto

Abra a pasta `projeto_sase` no Visual Studio Code ou em outro editor de sua preferência.

### Passo 2 – Iniciar o servidor

Abra um terminal na pasta do projeto e execute:

```bash
python servidor.py
```

O servidor deverá iniciar e aguardar as conexões dos terminais.

### Passo 3 – Iniciar os terminais

Abra outros três terminais, mantendo o servidor em execução.

Execute cada arquivo em um terminal separado:

**Terminal de Senhas:**

```bash
python terminal_senhas.py
```

**Terminal de Atendimento:**

```bash
python terminal_atendimento.py
```

**Terminal de Visualização:**

```bash
python terminal_visualizacao.py
```

### Passo 4 – Utilizar o sistema

Após iniciar os quatro módulos:

1. Utilize o Terminal de Senhas para gerar senhas normais ou prioritárias.
2. Utilize o Terminal de Atendimento para chamar a próxima senha.
3. Acompanhe a senha chamada no Terminal de Visualização.

Todos os módulos devem permanecer em execução durante a utilização do sistema.

## 6. Comunicação entre os módulos

A comunicação é realizada por meio do protocolo TCP, utilizando o endereço `127.0.0.1` e a porta `5000`.

As mensagens trocadas entre os módulos utilizam o formato JSON, permitindo que o servidor receba as solicitações, processe as informações e envie as respostas aos terminais.

## 7. Observações

- Os quatro módulos devem ser executados em terminais separados.
- O servidor precisa estar em execução antes dos demais módulos.
- Na configuração atual, o endereço `127.0.0.1` permite a comunicação entre os processos executados no mesmo computador.
- O projeto utiliza bibliotecas da própria linguagem Python, não sendo necessária a instalação de dependências externas.

---

**Projeto acadêmico desenvolvido para a disciplina de Sistemas Distribuídos.**