import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Đăng nhập thành công: {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong!")

@bot.command()
async def hello(ctx):
    await ctx.send(f"Xin chào {ctx.author.mention}!")

@bot.command()
async def say(ctx, *, text):
    await ctx.send(text)

@bot.command()
async def avatar(ctx, member: discord.Member = None):
    member = member or ctx.author
    await ctx.send(member.display_avatar.url)

@bot.command()
async def server(ctx):
    await ctx.send(f"Tên server: {ctx.guild.name}\nThành viên: {ctx.guild.member_count}")

@bot.command()
async def roll(ctx):
    await ctx.send(f"🎲 Bạn quay được: {random.randint(1, 100)}")

@bot.command()
async def clear(ctx, amount: int):
    await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f"Đã xóa {amount} tin nhắn.", delete_after=3)

bot.run(os.getenv("TOKEN"))