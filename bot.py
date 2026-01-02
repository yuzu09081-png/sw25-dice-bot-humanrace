import discord
from discord import app_commands
import os
import random
from flask import Flask
from threading import Thread

# --- 1. Replit用 停止防止サーバー ---
app = Flask('')
@app.route('/')
def home(): return "Bot 2 (Ultimate Character Creation 26) is running!"
def run(): app.run(host='0.0.0.0', port=8080)
def keep_alive(): Thread(target=run).start()

# --- 2. ボット設定 ---
TOKEN = os.getenv('DISCORD_BOT_TOKEN')
intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

# --- 3. 共通ダイス ---
def roll_2d6(): return str(random.randint(2, 12))
def roll_1d6(): return str(random.randint(1, 6))

@client.event
async def on_ready():
    await tree.sync()
    print(f'2個目のボット 起動成功: {client.user.name}')

# --- 4. コマンド群 ---

# 設定系
@tree.command(name="kcareer", description="経歴を振るよ")
async def kcareer(interaction: discord.Interaction):
    c1 = random.choice(["A", "A", "B", "B", "C", "C"])
    await interaction.response.send_message(f"経歴 {c1}-{roll_1d6()}-{roll_1d6()}")

@tree.command(name="kadventurereason", description="冒険に出た理由")
async def kadventurereason(interaction: discord.Interaction):
    await interaction.response.send_message(f"冒険に出た理由 {roll_1d6()}-{roll_1d6()}")

# 種族 1-10
@tree.command(name="khuman", description="人間")
async def khuman(interaction: discord.Interaction):
    await interaction.response.send_message(f"人間 A{roll_2d6()},B{roll_2d6()},C{roll_2d6()},D{roll_2d6()},E{roll_2d6()},F{roll_2d6()}")

@tree.command(name="kelf", description="エルフ")
async def kelf(interaction: discord.Interaction):
    await interaction.response.send_message(f"エルフ A{roll_2d6()},B{roll_2d6()},C{roll_1d6()},D{roll_2d6()},E{roll_2d6()},F{roll_2d6()}")

@tree.command(name="kdwarf", description="ドワーフ")
async def kdwarf(interaction: discord.Interaction):
    await interaction.response.send_message(f"ドワーフ A{roll_2d6()}+6,B{roll_1d6()},C{roll_2d6()},D{roll_2d6()},E{roll_1d6()},F{roll_2d6()}+6")

@tree.command(name="krabbit", description="タビット")
async def krabbit(interaction: discord.Interaction):
    await interaction.response.send_message(f"タビット A{roll_1d6()},B{roll_1d6()},C{roll_1d6()},D{roll_2d6()},E{roll_2d6()}+6,F{roll_2d6()}")

@tree.command(name="krobot", description="ルーンフォーク")
async def krobot(interaction: discord.Interaction):
    await interaction.response.send_message(f"ルーンフォーク A{roll_2d6()},B{roll_1d6()},C{roll_2d6()},D{roll_2d6()},E{roll_2d6()},F{roll_1d6()}")

@tree.command(name="kdemon", description="ナイトメア")
async def kdemon(interaction: discord.Interaction):
    await interaction.response.send_message(f"ナイトメア A{roll_2d6()},B{roll_2d6()},C{roll_1d6()},D{roll_1d6()},E{roll_2d6()},F{roll_2d6()}")

@tree.command(name="kbeastman", description="リカント")
async def kbeastman(interaction: discord.Interaction):
    await interaction.response.send_message(f"リカント A{roll_1d6()},B{roll_1d6()}+3,C{roll_2d6()},D{roll_2d6()},E{roll_1d6()}+6,F{roll_1d6()}")

@tree.command(name="kdragonpeople", description="リルドラケン")
async def kdragonpeople(interaction: discord.Interaction):
    await interaction.response.send_message(f"リルドラケン A{roll_1d6()},B{roll_2d6()},C{roll_2d6()},D{roll_2d6()}+6,E{roll_1d6()},F{roll_2d6()}")

# 種族 11-20
@tree.command(name="kgrassrunner", description="グラスランナー")
async def kgrassrunner(interaction: discord.Interaction):
    await interaction.response.send_message(f"グラスランナー A{roll_2d6()},B{roll_2d6()},C{roll_1d6()},D{roll_2d6()},E{roll_1d6()},F{roll_2d6()}")

@tree.command(name="kplantsandpeople", description="メリア")
async def kplantsandpeople(interaction: discord.Interaction):
    await interaction.response.send_message(f"メリア A{roll_1d6()},B{roll_1d6()},C{roll_1d6()},D{roll_2d6()},E{roll_1d6()},F{roll_1d6()}")

@tree.command(name="ktiens", description="ティエンス")
async def ktiens(interaction: discord.Interaction):
    await interaction.response.send_message(f"ティエンス A{roll_2d6()},B{roll_2d6()},C{roll_1d6()},D{roll_1d6()},E{roll_2d6()},F{roll_2d6()}")

@tree.command(name="kleprechaun", description="レプラカーン")
async def kleprechaun(interaction: discord.Interaction):
    await interaction.response.send_message(f"レプラカーン A{roll_2d6()},B{roll_1d6()},C{roll_2d6()},D{roll_2d6()},E{roll_2d6()},F{roll_2d6()}")

@tree.command(name="kalv", description="アルヴ")
async def kalv(interaction: discord.Interaction):
    await interaction.response.send_message(f"アルヴ A{roll_1d6()},B{roll_1d6()},C{roll_2d6()},D{roll_2d6()},E{roll_1d6()},F{roll_1d6()}")

@tree.command(name="kweakgaruda", description="ウィークガルーダ")
async def kweakgaruda(interaction: discord.Interaction):
    await interaction.response.send_message(f"ウィークガルーダ A{roll_2d6()},B{roll_2d6()},C{roll_2d6()},D{roll_2d6()},E{roll_2d6()},F{roll_2d6()}")

@tree.command(name="kweaktannozu", description="ウィークタンノズ")
async def kweaktannozu(interaction: discord.Interaction):
    await interaction.response.send_message(f"ウィークタンノズ A{roll_2d6()},B{roll_2d6()},C{roll_2d6()},D{roll_2d6()},E{roll_2d6()},F{roll_2d6()}")

@tree.command(name="kweakbasilisk", description="ウィークバジリスク")
async def kweakbasilisk(interaction: discord.Interaction):
    await interaction.response.send_message(f"ウィークバジリスク A{roll_2d6()},B{roll_2d6()},C{roll_2d6()},D{roll_2d6()},E{roll_2d6()},F{roll_2d6()}")

@tree.command(name="kweakminotaur", description="ウィークミノタウロス")
async def kweakminotaur(interaction: discord.Interaction):
    await interaction.response.send_message(f"ウィークミノタウロス A{roll_2d6()},B{roll_2d6()},C{roll_2d6()},D{roll_2d6()},E{roll_2d6()},F{roll_2d6()}")

@tree.command(name="kshadow", description="シャドウ")
async def kshadow(interaction: discord.Interaction):
    await interaction.response.send_message(f"シャドウ A{roll_1d6()},B{roll_1d6()},C{roll_2d6()},D{roll_2d6()},E{roll_2d6()},F{roll_2d6()}")

# 種族 21-26 (新機能)
@tree.command(name="ksoleil", description="ソレイユ")
async def ksoleil(interaction: discord.Interaction):
    await interaction.response.send_message(f"ソレイユ A{roll_1d6()},B{roll_2d6()},C{roll_1d6()},D{roll_2d6()},E{roll_1d6()},F{roll_2d6()}")

@tree.command(name="kspriggan", description="スプリガン")
async def kspriggan(interaction: discord.Interaction):
    await interaction.response.send_message(f"スプリガン A{roll_1d6()},B{roll_2d6()},C{roll_1d6()},D{roll_1d6()},E{roll_2d6()},F{roll_1d6()}")

@tree.command(name="kabyssborn", description="アビスボーン")
async def kabyssborn(interaction: discord.Interaction):
    await interaction.response.send_message(f"アビスボーン A{roll_2d6()},B{roll_1d6()},C{roll_1d6()},D{roll_2d6()},E{roll_2d6()},F{roll_1d6()}")

@tree.command(name="khyman", description="ハイマン")
async def khyman_race(interaction: discord.Interaction):
    await interaction.response.send_message(f"ハイマン A{roll_2d6()},B{roll_1d6()},C{roll_2d6()},D{roll_1d6()},E{roll_1d6()},F{roll_1d6()}")

@tree.command(name="kfluorite", description="フロウライト")
async def kfluorite(interaction: discord.Interaction):
    await interaction.response.send_message(f"フロウライト A{roll_2d6()},B{roll_2d6()},C{roll_2d6()},D{roll_2d6()},E{roll_1d6()},F{roll_2d6()}")

@tree.command(name="kdarkdwarf", description="ダークドワーフ")
async def kdarkdwarf(interaction: discord.Interaction):
    await interaction.response.send_message(f"ダークドワーフ A{roll_2d6()},B{roll_1d6()},C{roll_2d6()},D{roll_1d6()},E{roll_1d6()},F{roll_2d6()}")

# --- 5. 実行 ---
if __name__ == "__main__":
    keep_alive()
    client.run(TOKEN)