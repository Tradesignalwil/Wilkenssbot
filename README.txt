SUCCESS BOT — Telegram starter project

WHAT THIS PACKAGE DOES
- Starts a Telegram bot using the BotFather token.
- Responds to /start, /help, /signal, /access, and /status.
- Sends access requests to administrator Telegram IDs.
- Does not execute trades.
- Does not generate fabricated signals.

IMPORTANT POCKET OPTION OTC LIMITATION
Pocket Option OTC prices are not assumed to be available through a public,
authorized feed. This starter deliberately does not pretend to scan live OTC
markets. Before enabling automatic BUY/SELL alerts, connect a reliable,
authorized data source and validate it against the prices shown in the
Pocket Option app. Do not use unofficial scraping or account automation.

SETUP (a hosting service or computer is required)
1. Install dependencies:
   pip install -r requirements.txt
2. Set environment secrets:
   TELEGRAM_BOT_TOKEN = your BotFather token
   ADMIN_IDS = your numeric Telegram user ID (comma-separated for multiple admins)
   PRIVATE_GROUP_ID = optional private group ID (not yet used for automatic invites)
3. Run:
   python bot.py

RENDER DEPLOYMENT
1. In Render, create a new Blueprint and connect this GitHub repository.
2. Render will read render.yaml and create a background worker.
3. Add TELEGRAM_BOT_TOKEN as a secret environment variable when prompted.
   Do not commit the token to this repository.
4. Deploy the worker and check its logs for "SUCCESS BOT starting".
5. In Telegram, open the bot and send /start.

The worker must stay running to receive Telegram updates. The /signal command
will continue to report NO TRADE until an authorized market-data feed is
connected.

SECURITY
- Never paste your BotFather token into a public group, website, or chat.
- If the token is exposed, revoke it with BotFather and create a new one.
- Keep the token in a hosting provider's Secrets/Environment Variables area.

ACCESS / REFERRAL VERIFICATION
This starter forwards access requests to the administrator. It does not
automatically verify Pocket Option referrals because that requires an
authorized referral conversion/registration verification method from the
broker. Do not ask members to send passwords, one-time codes, or account
credentials. Review the broker's affiliate terms and disclose commissions.

NOT FINANCIAL ADVICE
Signals, if added later, are uncertain and can lose money. Test on demo first.
