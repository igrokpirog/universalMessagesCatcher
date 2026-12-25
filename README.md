Universal Messenger Desktop Notifier (MVP)

A lightweight desktop notification client built with Python that connects directly to Telegram via the MTProto API (Telethon) and delivers instant native Windows desktop notifications (winotify) for incoming private messages.

Why This Project?

• Zero-Delay Notifications: Bypasses mobile battery-saving delays by maintaining a persistent connection on the desktop.
• Distraction-Free Workflow: Delivers incoming private messages straight to your PC screen so you don't have to constantly check your phone while working.
• Noise Filtering: Automatically ignores group chats and channels, alerting you only about personal messages.

Tech Stack

• Language: Python 3.11+
• Telegram Client API: Telethon (MTProto)
• Desktop Notifications: Winotify (Windows 10/11)
• Environment Management: python-dotenv

Setup & Installation


1. Clone the repository

bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>

2. Create and activate a virtual environment

bash
python -m venv .venv
.venv\Scripts\activate

3. Install dependencies

bash
pip install -r requirements.txt

4. Configure environment variables

1. Log in to my.telegram.org and go to API development tools to get your api_id and api_hash.
2. Create a .env file in the root directory of the project and add your credentials:
env
TELEGRAM_API_ID=your_api_id
TELEGRAM_API_HASH=your_api_hash

5. Run the application

bash
python chpok.py

(Note: On the first run, you will be prompted in the terminal to enter your phone number, confirmation code, and 2FA password if enabled).

Roadmap

• [x] Telegram MTProto integration & real-time private message listener
• [x] Native Windows desktop toast notifications
• [ ] Priority contacts (VIP filters) and custom notification sounds
• [ ] FastAPI + WebSockets backend with a React/TypeScript UI
• [ ] Multi-messenger plugin architecture (WhatsApp / Discord support)