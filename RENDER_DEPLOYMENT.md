# 🚀 DEPLOY TO RENDER - Step by Step Guide

## Why Render?
✅ **Free tier** - No credit card needed for testing
✅ **Always online** - Runs 24/7 (free tier has limits)
✅ **Easy GitHub integration** - Auto-deploys on push
✅ **Database support** - SQLite works out of box
✅ **Professional URL** - `https://adonai-elevators.onrender.com`

---

## 📋 Prerequisites

You need:
- GitHub account (https://github.com/signup - free)
- Render account (https://render.com - free)
- Your code pushed to GitHub

---

## 🔧 Step 1: Push Code to GitHub

### Option 1A: If you already have GitHub repo
```powershell
cd g:\Python\adonai_qr_contact
git add .
git commit -m "Add Render deployment config"
git push
```

### Option 1B: Create new GitHub repo
1. Go to https://github.com/new
2. Create repository: `adonai-qr-contact`
3. In PowerShell:
```powershell
cd g:\Python\adonai_qr_contact
git init
git add .
git commit -m "Initial commit with Render config"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/adonai-qr-contact.git
git push -u origin main
```

---

## 🌐 Step 2: Deploy to Render

1. **Go to:** https://render.com
2. **Sign up** (free account)
3. **Connect your GitHub account** (authorize Render)
4. **Create new Web Service:**
   - Click "New +" → "Web Service"
   - Select your GitHub repo: `adonai-qr-contact`
   - Choose branch: `main`

5. **Configure:**
   - **Name:** `adonai-elevators` (this becomes your URL)
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Plan:** Free (for testing)

6. **Add Environment Variables:**
   - Click "Environment" or "Env vars"
   - Add these:
     ```
     GMAIL_EMAIL = adonaielevators@gmail.com
     GMAIL_PASSWORD = your-app-password-here
     ADMIN_PASSWORD = your-secure-password
     ```

7. **Deploy:**
   - Click "Create Web Service"
   - Wait 2-3 minutes for deployment
   - Check the URL (like: `https://adonai-elevators.onrender.com`)

---

## 📱 Your Worldwide URL

Once deployed, you'll have:
```
https://adonai-elevators.onrender.com
```

✅ Share this URL worldwide!
✅ Anyone can scan the QR code
✅ It works on any device, any network

---

## 🎯 Update Your QR Code

After deployment, update the QR code base URL in `app.py`:

Find line ~125:
```python
const contactInfoUrl = window.location.origin + '/contact-info';
```

This **automatically adapts** to:
- `http://localhost:5000` (local)
- `http://192.168.x.x:5000` (WiFi)
- `https://ngrok-url.app` (ngrok)
- `https://adonai-elevators.onrender.com` (Render)

**No changes needed!** It works everywhere automatically! ✅

---

## 🔒 Security Notes

⚠️ **IMPORTANT:**
- Never commit `.env` file to GitHub
- Add sensitive data only in Render dashboard
- Use strong `ADMIN_PASSWORD`
- Keep `GMAIL_PASSWORD` safe

---

## 🚨 Troubleshooting

### "Service failed to deploy"
- Check build logs in Render dashboard
- Make sure `requirements.txt` has all packages
- Check `Procfile` format (no spaces)

### "GMAIL_PASSWORD error"
- Make sure it's an [App Password, not regular password](https://myaccount.google.com/apppasswords)
- Remove spaces from password
- Gmail might need "Less secure apps" enabled

### "Port error"
- Make sure `app.run(port=5000)` is NOT used on Render
- Use: `app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))`

---

## 📊 Free Tier Limits

| Feature | Free Tier |
|---------|-----------|
| Uptime | 24/7 (with idle timeout) |
| Instances | 1 |
| Build time | 750 hours/month |
| Database | SQLite (file-based) |
| Bandwidth | Fair use |

**Note:** Free tier spins down after 15 min of inactivity (takes 10-30 sec to wake up)

---

## 💰 Upgrade Options

If you need always-on (no spin-down):
- **Starter Plan:** $7/month (recommended for business)
- **Pro Plan:** $12/month (more resources)

---

## ✅ Final Checklist

- [ ] GitHub account created
- [ ] Code pushed to GitHub
- [ ] Render account created
- [ ] Repository connected to Render
- [ ] Environment variables set
- [ ] Deployment successful
- [ ] URL working worldwide
- [ ] QR code functional

---

## 🎉 Done!

Your ADONAI ELEVATORS e-visiting card is now **LIVE WORLDWIDE!**

Share your Render URL:
```
https://adonai-elevators.onrender.com
```

Everyone can scan the QR code and see your contact info! 🌍

---

## 📞 Need Help?

- **Render Docs:** https://render.com/docs
- **Flask Deployment:** https://flask.palletsprojects.com/deploying/
- **Troubleshooting:** Check Render logs in dashboard

