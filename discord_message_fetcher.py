#!/usr/bin/env python3

import os
import json
import discord
import unicodedata
from datetime import datetime

CONFIG_FILE = "config.json"
OUTPUT_DIR = "messages_archive"


# ================================================================
# ---------------------- CONFIGURAÇÃO -----------------------------
# ================================================================

def normalize(text: str) -> str:
    """Remove acentos e converte para minúsculas, para comparação robusta."""
    if not text:
        return ""
    text = unicodedata.normalize("NFKD", text.strip().lower())
    return text.encode("ascii", "ignore").decode("ascii")


def ensure_output_dir():
    """Cria o diretório de saída, se não existir."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)


def load_or_create_config():
    """Lê ou cria o arquivo de configuração com as credenciais da API."""
    if os.path.exists(CONFIG_FILE):
        print("🔍 Arquivo de configuração encontrado.")
        use_existing = input("Deseja usar as credenciais existentes? (s/n): ").strip().lower()
        if use_existing == "s":
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
    
    print("\n🔧 Vamos configurar o acesso ao Discord Bot.\n")
    token = input("Token do bot: ").strip()
    guild_id = input("ID do servidor (Guild ID): ").strip()
    channel_id = input("ID do canal: ").strip()
    user_id = input("ID do usuário padrão: ").strip()

    config = {
        "token": token,
        "guild_id": guild_id,
        "channel_id": channel_id,
        "user_id": user_id,
    }

    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=4)

    print("✅ Arquivo config.json criado com sucesso.\n")
    return config


# ================================================================
# -------------------- COLETA DE MENSAGENS ------------------------
# ================================================================

def extract_message_text(msg: discord.Message) -> str:
    """Extrai texto de qualquer tipo de mensagem (texto, embed, anexo, comando)."""
    if msg.content:
        return msg.content
    if msg.embeds:
        emb = msg.embeds[0]
        title = emb.title or ""
        desc = emb.description or ""
        return f"[Embed] {title} {desc}".strip()
    if msg.attachments:
        return " ".join(f"[Anexo: {a.filename}]" for a in msg.attachments)
    if msg.interaction:
        return f"[Comando: {msg.interaction.name}]"
    return "[Mensagem sem texto]"


async def fetch_and_save_messages(channel: discord.TextChannel, user_id: int, pattern: str):
    """Busca as mensagens de um usuário, aplica o filtro e salva nos arquivos organizados."""
    normalized_pattern = normalize(pattern)
    messages_to_save = []

    print(f"\n🔎 Procurando mensagens do usuário {user_id} que comecem com: '{pattern or 'NENHUM (todas)'}'")

    async for msg in channel.history(limit=None, oldest_first=True):
        if msg.author.id != user_id:
            continue

        text = extract_message_text(msg)
        ntext = normalize(text)

        if not normalized_pattern or ntext.startswith(normalized_pattern):
            messages_to_save.append((msg.created_at, text))

    if not messages_to_save:
        print("⚠️ Nenhuma mensagem correspondente encontrada.")
        return

    # Salvar mensagens por mês/ano
    for date, content in messages_to_save:
        year_dir = os.path.join(OUTPUT_DIR, str(date.year))
        os.makedirs(year_dir, exist_ok=True)

        file_name = f"User_{user_id}_{date.strftime('%m_%B')}.txt"
        file_path = os.path.join(year_dir, file_name)

        with open(file_path, "a", encoding="utf-8") as f:
            f.write(f"[{date:%Y-%m-%d %H:%M:%S}] {content}\n")

    print(f"💾 {len(messages_to_save)} mensagens salvas em: {os.path.abspath(OUTPUT_DIR)}")


# ================================================================
# -------------------- CLIENTE DISCORD.PY -------------------------
# ================================================================

class MessageFetcher(discord.Client):
    def __init__(self, *, config, pattern, user_id):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.messages = True
        intents.guilds = True
        super().__init__(intents=intents)
        self.config = config
        self.pattern = pattern
        self.user_id = user_id

    async def on_ready(self):
        print(f"\n✅ Conectado como: {self.user}")

        channel = self.get_channel(int(self.config["channel_id"]))
        if not channel:
            print("❌ Canal não encontrado ou sem acesso.")
            await self.close()
            return

        perms = channel.permissions_for(channel.guild.me)
        if not perms.view_channel or not perms.read_message_history:
            print("🚫 O bot não tem permissão para ver ou ler o histórico deste canal.")
            await self.close()
            return

        await fetch_and_save_messages(channel, int(self.user_id), self.pattern)
        await self.close()


# ================================================================
# ------------------------ EXECUÇÃO -------------------------------
# ================================================================

def main():
    print("=== Discord Message Fetcher ===")
    config = load_or_create_config()
    ensure_output_dir()

    user_id = input(f"ID do usuário alvo (Enter para usar {config['user_id']}): ").strip() or config["user_id"]
    pattern = input("Digite o padrão de início (ex: Daily Report, deixe em branco para todas): ").strip()

    client = MessageFetcher(config=config, pattern=pattern, user_id=user_id)
    client.run(config["token"])


if __name__ == "__main__":
    main()
