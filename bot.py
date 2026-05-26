import discord
import os
from dotenv import load_dotenv
from openai import AsyncOpenAI

# load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

client = discord.Client(intents=intents)
openai = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

PREMIUM_ROLE_ID = 1505683878822547536

# Stockage des alertes
alertes = []

def is_premium(member):
    return any(role.id == PREMIUM_ROLE_ID for role in member.roles)

@client.event
async def on_ready():
    print(f"✅ Bot connecté → {client.user} | Prêt à l'emploi")

@client.event
async def on_message(message):
    if message.author.bot:
        return

    content = message.content.lower().strip()

    # ====================== ALERTE ======================
    if content.startswith("!alerte"):
        if not is_premium(message.author):
            await message.channel.send("❌ Cette commande est réservée aux Premium.")
            return

        recherche = message.content[7:].strip()
        if not recherche:
            await message.channel.send("❌ Exemple : `!alerte Nike Dunk Low Panda taille 42`")
            return

        alertes.append({"user": message.author.id, "recherche": recherche})
        await message.channel.send(f"✅ Alerte enregistrée : **{recherche}**")

    # ====================== SUPPRIMER ALERTE ======================
    elif content.startswith("!supprime_alerte") or content.startswith("!stop_alerte"):
        if not is_premium(message.author):
            await message.channel.send("❌ Cette commande est réservée aux Premium.")
            return

        # Pour simplifier : on supprime toutes les alertes de l'utilisateur
        user_alertes = [a for a in alertes if a["user"] != message.author.id]
        removed = len(alertes) - len(user_alertes)
        alertes.clear()
        alertes.extend(user_alertes)

        if removed > 0:
            await message.channel.send(f"✅ Toutes tes alertes ont été supprimées ({removed} alerte(s)).")
        else:
            await message.channel.send("❌ Tu n'avais aucune alerte active.")

    # ====================== AIDE ======================
    elif content.startswith("!aide") or content.startswith("!help"):
        embed = discord.Embed(title="📋 Commandes du Bot", color=0x00ff88)
        embed.add_field(name="!alerte [recherche]", value="Ex: !alerte Nike Dunk Low Panda taille 42", inline=False)
        embed.add_field(name="!supprime_alerte", value="Supprime toutes tes alertes", inline=False)
        embed.add_field(name="!aide", value="Affiche ce menu", inline=False)
        await message.channel.send(embed=embed)

client.run(os.getenv("DISCORD_TOKEN"))
