# 🌍 WORLDWIDE DEPLOYMENT GUIDE - ADONAI ELEVATORS

## Quick Setup (3 easy steps)

### Option 1: Using ngrok (Free, Instant)

**Step 1: Download ngrok**
- Go to: https://ngrok.com/download
- Download for Windows (64-bit)
- Extract the `ngrok.exe` file to your project folder: `g:\Python\adonai_qr_contact\`

**Step 2: Open two terminals**

Terminal 1 - Run Flask App:
```powershell
cd g:\Python\adonai_qr_contact
python app.py
```
This starts your app on `http://localhost:5000`

Terminal 2 - Run ngrok:
```powershell
cd g:\Python\adonai_qr_contact
.\ngrok http 5000
```

**Step 3: Share the URL**
- ngrok will show you a public URL like: `https://abc123.ngrok-free.app`
- Share this URL worldwide! Anyone can access it

✅ Your app is now live worldwide!

---

### Option 2: Free Permanent Cloud Hosting (Railway)

**Better for long-term use (keeps running 24/7)**

1. Go to: https://railway.app
2. Sign up with GitHub
3. Click "Create New Project" → "Deploy from GitHub"
4. Select your GitHub repo with this code
5. Railway automatically deploys it!
6. Get permanent URL like: `https://adonai-elevators.up.railway.app`

**Benefits:**
- ✅ Always online (24/7)
- ✅ Free tier available
- ✅ Professional URL
- ✅ Easy to maintain

---

### Option 3: Temporary (No Installation)

Using https://www.localtonet.com or https://share.getgot.com
- Just paste your localhost URL
- Get instant worldwide access
- Works for quick demos

---

## Important Notes:

⚠️ **ngrok URL changes when you restart**
- Each time you restart ngrok, you get a NEW URL
- For permanent URL use Railway/Render

📱 **QR Code Update**
- After deploying, update the QR code base URL in `app.py` line 127
- Change from `http://localhost:5000` to your new public URL

🔒 **Security**
- Your data is transmitted over HTTPS
- Whitelist still protects contact form
- Email OTP verification still works

---

## Which Should I Choose?

| Method | Setup Time | Cost | Always Online | Best For |
|--------|-----------|------|---------------|----------|
| ngrok | 5 min | Free | ❌ (temp) | Testing, Demos |
| Railway | 10 min | Free/Paid | ✅ Yes | Production |
| Render | 10 min | Free/Paid | ✅ Yes | Production |
| AWS | 30 min | Free/Paid | ✅ Yes | Large Scale |

---

## Need Help?

📞 For ngrok issues: https://ngrok.com/docs
🚆 For Railway issues: https://docs.railway.app
📧 Ask in comments if stuck!

