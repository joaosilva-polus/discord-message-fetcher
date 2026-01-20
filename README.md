# 🛰️ Discord Message Fetcher

Ferramenta desenvolvida em **Python** para **coletar mensagens de usuários em canais do Discord**, utilizada internamente para gerar relatórios e acompanhar registros de mensagens formatadas (como *Daily Reports*).

O script conecta-se ao **bot corporativo** do Discord e salva as mensagens selecionadas em **arquivos de texto** organizados por **mês e ano**, incluindo **data e hora exatas** das postagens.

---

## 🧩 Funcionalidades

* 📥 Coleta mensagens de **qualquer usuário** em um canal específico.
* 🔎 Permite filtrar mensagens que **comecem com um padrão específico** (ex: “Daily Report”).
* 💾 Armazena automaticamente as mensagens em arquivos `.txt` separados por **mês/ano**.
* 🧱 Suporte a mensagens de texto, *embeds*, *anexos* e *comandos*.
* ⚙️ Criação automática do arquivo de configuração (`config.json`) e estrutura de pastas.
* 🛠️ Permite reuso das credenciais salvas sem necessidade de reconfiguração.

---

## 📁 Estrutura do Projeto

```txt
discord_message_fetcher/
│
├── discord_message_fetcher.py   # Script principal (único arquivo necessário)
├── config.json                   # Gerado automaticamente na primeira execução
├── requirements.txt              # Dependências Python
└── messages_archive/             # Diretório criado com os arquivos de saída
    └── 2026/
        ├── User_123456789_01_January.txt
        ├── User_123456789_02_February.txt
        └── ...
```

---

## ⚙️ Requisitos

* **Python 3.9+**
* **Token do bot corporativo** (fornecido internamente pela equipe responsável)
* O bot **adicionado ao servidor** e com acesso ao canal desejado
* O bot deve ter a permissão **“Message Content Intent”** ativada no [Discord Developer Portal](https://discord.com/developers/applications)
* Permissões mínimas no canal:

  * Ver Canal ✅
  * Ler Mensagens ✅
  * Ler Histórico de Mensagens ✅

---

## 🚀 Instalação

1. **Crie e ative um ambiente virtual (opcional, mas recomendado):**

   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux / macOS
   venv\Scripts\activate      # Windows
   ```

2. **Instale as dependências:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Coloque o token corporativo fornecido internamente** em mãos (você precisará dele apenas uma vez).

---

## 🕹️ Uso

### 1️⃣ Primeira execução (configuração inicial)

Execute o script:

```bash
python discord_message_fetcher.py
```

O programa pedirá as seguintes informações:

| Informação       | Descrição                                         |
| ---------------- | ------------------------------------------------- |
| **Token do bot** | Token interno fornecido pela equipe.              |
| **Guild ID**     | ID do servidor do Discord onde o bot está.        |
| **Channel ID**   | ID do canal de onde as mensagens serão coletadas. |
| **User ID**      | ID do usuário padrão (pode ser alterado depois).  |

Após inserir os dados, o script criará o arquivo `config.json`, contendo essas informações.
Na próxima execução, você poderá optar por reutilizar o arquivo existente.

---

### 2️⃣ Execuções seguintes (coleta de mensagens)

Ao rodar novamente o script:

```bash
python discord_message_fetcher.py
```

Ele perguntará:

1. **ID do usuário**
   → Pressione **Enter** para usar o usuário padrão definido no `config.json`.
   → Ou insira o ID de outro usuário para coletar mensagens dele.

2. **Padrão de início das mensagens**
   → Digite o texto inicial que as mensagens devem ter (ex: `Daily Report`).
   → Ou deixe em branco para coletar **todas as mensagens** do usuário.

---

## 💾 Saída

Os arquivos gerados ficam organizados em:

```
messages_archive/
└── 2026/
    ├── User_123456789_01_January.txt
    ├── User_123456789_02_February.txt
```

Cada linha contém a **data, hora e conteúdo** da mensagem:

```
[2026-01-04 11:00:23] Daily Report - João Vitor
[2026-01-05 11:02:45] Daily Report - João Vitor
```

> ⚠️ Se aparecer `[Mensagem sem texto]`, significa que a mensagem original é um *embed*, *anexo* ou *comando* sem texto direto.

---

## 🧠 Observações Importantes

* O script **não envia** nem **modifica** mensagens — ele apenas **lê** e **salva**.
* O bot precisa estar **presente no servidor** e com as **permissões corretas**.
* Caso o script não consiga ler mensagens, verifique:

  1. Se o bot está dentro do canal alvo.
  2. Se o **“Message Content Intent”** está ativado no Developer Portal.
  3. Se o token usado é válido.

---

## 🔒 Segurança

* **O token do bot é confidencial.**
  Ele será fornecido pela equipe interna e **não deve ser compartilhado ou publicado**.
* Caso ocorra comprometimento, o token pode ser regenerado no Discord Developer Portal.
* O arquivo `config.json` deve permanecer privado, pois contém credenciais sensíveis.

---

## 🧾 Exemplo de uso prático

### Coletar relatórios diários de um usuário específico

```bash
python discord_message_fetcher.py
# ID do usuário: 987654321012345678
# Padrão: Daily Report
```

### Coletar todas as mensagens do mesmo usuário

```bash
python discord_message_fetcher.py
# ID do usuário: 987654321012345678
# Padrão: [deixe em branco]
```

### Coletar mensagens de outro usuário

```bash
python discord_message_fetcher.py
# ID do usuário: 123456789123456789
# Padrão: !daily
```

---

## 🧩 Troubleshooting (erros comuns)

| Erro                   | Causa provável                                | Solução                                                         |
| ---------------------- | --------------------------------------------- | --------------------------------------------------------------- |
| `403 Forbidden`        | O bot não tem acesso ao canal.                | Dê permissão de leitura e histórico no canal.                   |
| `[Mensagem sem texto]` | Mensagem enviada via embed, anexo ou comando. | Conteúdo não textual — esperado.                                |
| `Token inválido`       | Token incorreto ou expirado.                  | Regere o token e atualize o `config.json`.                      |
| `Unclosed connector`   | Conexão encerrada incorretamente.             | Corrigido nesta versão — use Python 3.9+ e `discord.py==2.3.2`. |

---

## 👨‍💻 Autor / Equipe

**Desenvolvido por:** João Vitor
**Versão:** `v1.0`
**Ano:** 2026

---

> 💬 *Para dúvidas técnicas ou suporte, entre em contato com o responsável pelo bot na equipe de automação.*

---

## 🆔 Como obter os IDs do Discord (Guild ID, Channel ID e User ID)

Para que o script funcione corretamente, é necessário informar os **IDs numéricos** do servidor, canal e usuário.
Esses identificadores não são exibidos por padrão no Discord, mas podem ser obtidos facilmente ativando o modo de desenvolvedor.

### 🧭 Passo 1 — Ativar o modo desenvolvedor

1. Abra o **Discord** (versão desktop ou web).
2. Clique no ícone de **⚙️ Configurações de Usuário** (ao lado do seu nome).
3. Vá até **Avançado** no menu lateral esquerdo.
4. Ative a opção **Modo desenvolvedor** ✅.

---

### 🏠 Obter o **Guild ID** (ID do servidor)

1. Clique com o **botão direito** sobre o **ícone do servidor** (na barra lateral esquerda).
2. Clique em **Copiar ID**.
3. Cole esse número quando o script pedir o **ID do servidor**.

---

### 💬 Obter o **Channel ID** (ID do canal)

1. Acesse o canal de texto desejado.
2. Clique com o **botão direito** sobre o nome do canal.
3. Escolha **Copiar ID**.
4. Esse é o número que deve ser informado como **Channel ID**.

---

### 👤 Obter o **User ID** (ID do usuário)

1. Encontre o usuário no chat, lista de membros ou em uma mensagem dele.
2. Clique com o **botão direito** sobre o nome do usuário.
3. Selecione **Copiar ID**.
4. Use esse valor como **User ID** no script.

---

### 📋 Exemplo de IDs válidos

| Tipo                | Exemplo de ID        |
| ------------------- | -------------------- |
| Servidor (Guild ID) | `109283746581927364` |
| Canal (Channel ID)  | `109283759374982100` |
| Usuário (User ID)   | `184736495827364500` |

> 💡 Dica: Os IDs são compostos apenas por números — se o valor copiado contiver letras ou símbolos, é provável que não seja o ID correto.

