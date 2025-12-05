# 🚀 Free Deployment Guide

This guide will help you deploy the Cryptographic Algorithms Web Application for free on popular platforms.

## Free Deployment Options

### Option 1: Render (Recommended - Easiest)

**Render** offers free hosting with automatic deployments from GitHub.

#### Steps:

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/YOUR_USERNAME/crypto_app.git
   git push -u origin main
   ```

2. **Deploy on Render**
   - Go to [render.com](https://render.com) and sign up/login
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name**: crypto-app (or any name)
     - **Environment**: Python 3
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `gunicorn app:app`
     - **Plan**: Free
   - Click "Create Web Service"
   - Your app will be live at: `https://your-app-name.onrender.com`

3. **Set Environment Variables** (Optional)
   - In Render dashboard → Environment
   - Add: `FLASK_ENV=production`
   - Add: `SECRET_KEY=your-secret-key-here` (generate a strong random key)

### Option 2: Railway

**Railway** provides free tier with $5 credit monthly.

#### Steps:

1. **Push to GitHub** (same as above)

2. **Deploy on Railway**
   - Go to [railway.app](https://railway.app) and sign up
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repository
   - Railway auto-detects Python and deploys
   - Your app will be live automatically

3. **Configure** (if needed)
   - Add environment variable: `FLASK_ENV=production`
   - Railway provides a free domain automatically

### Option 3: Vercel (Alternative)

**Vercel** has a free tier but requires a `vercel.json` configuration.

#### Steps:

1. **Create vercel.json** (already included if needed)
2. **Deploy via Vercel CLI**:
   ```bash
   npm i -g vercel
   vercel
   ```
3. Or connect GitHub repo in Vercel dashboard

### Option 4: Fly.io

**Fly.io** offers free tier with generous limits.

#### Steps:

1. **Install Fly CLI**:
   ```bash
   curl -L https://fly.io/install.sh | sh
   ```

2. **Login and Launch**:
   ```bash
   fly auth login
   fly launch
   ```

3. **Deploy**:
   ```bash
   fly deploy
   ```

## Quick Deploy Commands

### For Render/Railway:
```bash
# Initialize git (if not done)
git init
git add .
git commit -m "Ready for deployment"

# Push to GitHub
git remote add origin https://github.com/YOUR_USERNAME/crypto_app.git
git push -u origin main
```

## Environment Variables

Set these in your deployment platform:

- `FLASK_ENV=production` (for production mode)
- `SECRET_KEY=your-random-secret-key` (generate a strong key)

## Generate Secret Key

```python
import secrets
print(secrets.token_hex(32))
```

## Post-Deployment Checklist

- ✅ App is accessible via URL
- ✅ All pages load correctly
- ✅ API endpoints work
- ✅ File uploads work (check uploads folder permissions)
- ✅ Dark mode toggle works
- ✅ No console errors

## Troubleshooting

### App won't start
- Check logs in deployment platform
- Verify `gunicorn` is in requirements.txt
- Ensure `Procfile` exists with correct command

### 500 Errors
- Check environment variables
- Verify all dependencies are installed
- Check file permissions for uploads folder

### Static files not loading
- Ensure `static/` folder structure is correct
- Check Flask static folder configuration

## Free Tier Limits

- **Render**: Free tier may spin down after inactivity (wakes on request)
- **Railway**: $5 credit/month, pay-as-you-go after
- **Vercel**: Generous free tier for serverless
- **Fly.io**: Free tier with resource limits

## Recommended: Render

Render is recommended because:
- ✅ Truly free tier
- ✅ Easy GitHub integration
- ✅ Automatic deployments
- ✅ Free SSL certificate
- ✅ Simple setup

Your app will be live in minutes! 🎉

