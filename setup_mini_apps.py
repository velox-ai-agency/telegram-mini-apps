#!/usr/bin/env python3
"""
Telegram Mini Apps Setup for Velox AI
Configures bot menu and web apps
"""

import requests
import json

BOT_TOKEN = "8785087644:AAFK_Y5PLOblfBiU52k9eI6Y1kAaMw_wo_w"

# Mini Apps URLs (GitHub Pages)
REAL_ESTATE_APP_URL = "https://velox-ai-agency.github.io/telegram-mini-apps/real-estate-app/"
NEWS_DASHBOARD_URL = "https://velox-ai-agency.github.io/telegram-mini-apps/news-dashboard/"

def set_bot_commands():
    """Set bot commands"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/setMyCommands"
    
    commands = [
        {"command": "start", "description": "ابدأ"},
        {"command": "properties", "description": "العقارات المتاحة"},
        {"command": "search", "description": "بحث عن عقار"},
        {"command": "contact", "description": "تواصل معنا"},
        {"command": "dashboard", "description": "لوحة التحكم"}
    ]
    
    response = requests.post(url, json={"commands": commands})
    print(f"Commands: {response.status_code}")
    return response.json()

def set_bot_menu_button():
    """Set bot menu button with web app"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/setChatMenuButton"
    
    # This would need to be set per-chat
    payload = {
        "menu_button": {
            "type": "web_app",
            "text": "العقارات",
            "web_app": {
                "url": REAL_ESTATE_APP_URL
            }
        }
    }
    
    response = requests.post(url, json=payload)
    print(f"Menu Button: {response.status_code}")
    return response.json()

def send_mini_app_keyboard(chat_id):
    """Send keyboard with mini app buttons"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    
    keyboard = {
        "inline_keyboard": [
            [
                {
                    "text": "🏠 العقارات",
                    "web_app": {"url": REAL_ESTATE_APP_URL}
                }
            ],
            [
                {
                    "text": "📊 لوحة التحكم",
                    "web_app": {"url": NEWS_DASHBOARD_URL}
                }
            ]
        ]
    }
    
    payload = {
        "chat_id": chat_id,
        "text": "🤖 مرحباً في Velox AI!\n\nاختر من القائمة:",
        "reply_markup": keyboard
    }
    
    response = requests.post(url, json=payload)
    return response.json()

def get_me():
    """Get bot info"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/getMe"
    response = requests.get(url)
    return response.json()

def main():
    print("=" * 50)
    print("🤖 Telegram Mini Apps Setup")
    print("=" * 50)
    print()
    
    # Get bot info
    bot_info = get_me()
    print(f"Bot: @{bot_info['result']['username']}")
    print(f"Name: {bot_info['result']['first_name']}")
    print()
    
    # Set commands
    print("Setting commands...")
    result = set_bot_commands()
    print(f"✅ Commands set: {result}")
    print()
    
    # Send test message with keyboard
    print("Sending mini app keyboard to channel...")
    result = send_mini_app_keyboard("-1003551438306")
    print(f"✅ Message sent: {result.get('ok', False)}")
    print()
    
    print("=" * 50)
    print("✅ Setup Complete!")
    print()
    print("📱 Mini Apps:")
    print(f"   Real Estate: {REAL_ESTATE_APP_URL}")
    print(f"   Dashboard: {NEWS_DASHBOARD_URL}")
    print()
    print("💡 Next steps:")
    print("   1. Host the apps on your server")
    print("   2. Update URLs in this script")
    print("   3. Test the mini apps")

if __name__ == "__main__":
    main()
