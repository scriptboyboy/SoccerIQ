import discord
from discord.ext import commands

# Initialize the bot with a command prefix
bot = commands.Bot(command_prefix='!')

# Load cogs
@bot.event
def on_ready():
    print(f'Logged in as: {bot.user.name}')
    print('------')
    # Load cogs here
    # bot.load_extension('cog_name')

# Define core functionality
@bot.command()
async def ping(ctx):
    await ctx.send('Pong!')

# Run the bot with your token
bot.run('YOUR_BOT_TOKEN')