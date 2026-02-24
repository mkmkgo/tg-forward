from telethon import TelegramClient, events
import asyncio
import os

# 从环境变量读取参数（Render 更安全）
API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SOURCE_ID = int(os.getenv("SOURCE_ID"))
DEST_ID = int(os.getenv("DEST_ID"))
PHONE = os.getenv("PHONE")

client = TelegramClient("tg_session", API_ID, API_HASH)

@client.on(events.NewMessage(chats=SOURCE_ID))
async def forward_message(event):
    try:
        await client.forward_messages(DEST_ID, event.message)
        print(f"✅ 转发成功")
    except Exception as e:
        print(f"❌ 转发失败：{e}")

async def main():
    await client.start(phone=PHONE)
    print("✅ 登录成功，监听中...")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())