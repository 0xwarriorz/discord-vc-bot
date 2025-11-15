import discord
import asyncio
import os

TOKEN = os.getenv("DISCORD_TOKEN")  # خذه من Environment Variable في Render
GUILD_ID = 1338868975081230437
VC_ID = 1427598102860267561

intents = discord.Intents.default()
client = discord.Client(intents=intents)

async def connect_to_vc():
    await client.wait_until_ready()
    guild = client.get_guild(GUILD_ID)

    if guild is None:
        print("❌ السيرفر مش موجود — GUILD_ID غلط")
        return

    vc = guild.get_channel(VC_ID)

    # لو الـ ID غلط — ياخد أول قناة صوتية
    if vc is None:
        for ch in guild.voice_channels:
            vc = ch
            print(f"⚠️ ID غلط — تم اختيار القناة: {ch.name}")
            break

    if vc is None:
        print("❌ لا توجد قنوات صوتية في السيرفر")
        return

    while True:
        try:
            # لو البوت مش متصل إطلاقاً
            if not client.voice_clients:
                await vc.connect()
                print("🔗 البوت اتصل بالقناة")
            else:
                voice_client = client.voice_clients[0]

                # لو البوت في قناة غلط
                if voice_client.channel.id != vc.id:
                    await voice_client.move_to(vc)
                    print("➡️ تم نقل البوت للقناة المحددة")
        except Exception as e:
            print(f"⚠️ Error: {e}")

        await asyncio.sleep(15)  # يتحقّق كل 15 ثانية

@client.event
async def on_ready():
    print(f"✅ Logged in as {client.user}")
    client.loop.create_task(connect_to_vc())

if not TOKEN:
    print("❌ خطأ: متغير البيئة DISCORD_TOKEN مش موجود")
else:
    client.run(TOKEN)
