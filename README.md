# Telegram Mini Apps - Velox AI

Two Telegram Mini Apps for Velox AI.

---

## 📱 Apps

### 1. Real Estate App
- Browse properties
- Chat with AI assistant
- Contact agent

### 2. News Dashboard
- Channel statistics
- Post management
- Quick actions

---

## 🚀 Quick Start

### 1. Start Local Server

```bash
cd /home/hnaga/Velox-Agency-Core/telegram-mini-apps
python3 server.py
```

### 2. Expose with ngrok

```bash
ngrok http 8080
```

### 3. Update URLs

Edit `setup_mini_apps.py` and update URLs:
```python
REAL_ESTATE_APP_URL = "https://your-ngrok-url.ngrok.io/real-estate"
NEWS_DASHBOARD_URL = "https://your-ngrok-url.ngrok.io/news-dashboard"
```

### 4. Run Setup

```bash
python3 setup_mini_apps.py
```

---

## 📂 Structure

```
telegram-mini-apps/
├── real-estate-app/
│   └── index.html      # Real Estate Mini App
├── news-dashboard/
│   └── index.html      # News Dashboard Mini App
├── server.py           # Local HTTP server
├── setup_mini_apps.py  # Bot setup script
└── README.md           # This file
```

---

## 🔗 Bot Commands

| Command | Description |
|---------|-------------|
| `/start` | Start bot |
| `/properties` | View properties |
| `/search` | Search property |
| `/contact` | Contact us |
| `/dashboard` | Admin dashboard |

---

## 🎨 Features

### Real Estate App
- ✅ Property listings
- ✅ Search & filter
- ✅ Chat with bot
- ✅ Share properties
- ✅ Contact agent

### News Dashboard
- ✅ Subscriber stats
- ✅ Weekly charts
- ✅ Post management
- ✅ Quick actions
- ✅ Recent posts

---

## 📝 Development

### Test Locally

1. Open `real-estate-app/index.html` in browser
2. Telegram WebApp API will not work (needs Telegram context)
3. For full testing, use ngrok

### Customize

Edit the HTML files:
- `real-estate-app/index.html` - Real Estate UI
- `news-dashboard/index.html` - Dashboard UI

---

## 🔒 Security

- HTTPS required for production
- Validate user data from Telegram
- Don't expose sensitive data

---

## 📞 Support

- Email: hi@veloxai.work
- Website: veloxai.work

---

*Built by Velox AI*
