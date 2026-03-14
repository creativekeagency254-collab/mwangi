# PayBoard v2

Paystack-powered payment dashboard. Sends M-Pesa STK push, auto-detects payment success by polling Paystack's verify endpoint every 5 seconds. Works as a web app (Vercel) and Chrome/Edge browser extension.

## Deploy to Vercel
```bash
git init && git add . && git commit -m "PayBoard v2"
git remote add origin https://github.com/YOUR_USERNAME/payboard.git
git push -u origin main
```
Then: vercel.com → New Project → import repo → Framework: Other → Deploy

## Install as Chrome Extension
1. `pip install pillow && python3 generate_icons.py`
2. `chrome://extensions/` → Developer Mode → Load unpacked → select this folder

## How payment detection works
1. STK push sent via Paystack `/charge` endpoint
2. Customer gets M-Pesa prompt on their phone
3. App polls `/transaction/verify/{ref}` every 5 seconds (up to 2 minutes)
4. On confirmation → status updates from PENDING → SUCCESS, balance credited
5. If STK push fails (CORS/network) → Paystack popup opens as fallback

## API Keys
Pre-loaded on first run. Change anytime in Settings tab → Paystack API Keys.
Keys stored in browser localStorage only — never sent anywhere except api.paystack.co.

## Regenerate your keys
https://dashboard.paystack.com → Settings → API Keys & Webhooks
