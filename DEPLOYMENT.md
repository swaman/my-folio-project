# Deploy to Render.com - Step by Step Guide

## Prerequisites
- GitHub account
- Render.com account (free tier available)
- Your Google Drive links ready

## Step 1: Push Code to GitHub

### 1.1 Initialize Git (if not already done)
```bash
cd /Users/amansingh/portfolio_project
git init
git add .
git commit -m "Initial commit - Portfolio ready for deployment"
```

### 1.2 Create GitHub Repository
1. Go to [github.com](https://github.com) and sign in
2. Click the **"+"** icon → **"New repository"**
3. Repository name: `shreya-kumari-portfolio` (or any name you prefer)
4. Description: "Creative Portfolio Website"
5. Keep it **Public** (free Render tier requires public repos)
6. **Don't** initialize with README (you already have one)
7. Click **"Create repository"**

### 1.3 Push to GitHub
```bash
# Replace YOUR_USERNAME with your GitHub username
git remote add origin https://github.com/YOUR_USERNAME/shreya-kumari-portfolio.git
git branch -M main
git push -u origin main
```

## Step 2: Deploy on Render.com

### 2.1 Sign Up / Sign In
1. Go to [render.com](https://render.com)
2. Click **"Get Started for Free"** or **"Sign In"**
3. Sign up with GitHub (recommended) to connect your account

### 2.2 Create New Web Service
1. Once logged in, click **"New +"** button (top right)
2. Select **"Web Service"**

### 2.3 Connect Repository
1. Click **"Connect account"** if not already connected
2. Authorize Render to access your GitHub repositories
3. Find and select your repository: `shreya-kumari-portfolio`
4. Click **"Connect"**

### 2.4 Configure Service Settings

Fill in the following:

- **Name**: `shreya-kumari-portfolio` (or your preferred name)
- **Region**: Choose closest to you (e.g., `Oregon (US West)`)
- **Branch**: `main`
- **Root Directory**: Leave empty (or `./` if needed)
- **Runtime**: `Python 3`
- **Build Command**: 
  ```
  pip install -r requirements.txt
  ```
- **Start Command**: 
  ```
  gunicorn app:app
  ```

### 2.5 Environment Variables (Optional)
You can add environment variables if needed:
- Click **"Advanced"** → **"Add Environment Variable"**
- For production, you might want:
  - `FLASK_ENV` = `production`
  - `PORT` = `10000` (Render uses this automatically, but you can set it)

### 2.6 Deploy
1. Scroll down and click **"Create Web Service"**
2. Render will start building and deploying your app
3. Wait 2-5 minutes for the build to complete
4. You'll see build logs in real-time

### 2.7 Get Your Live URL
Once deployment is successful:
- Your site will be live at: `https://shreya-kumari-portfolio.onrender.com`
- (The URL format is: `https://YOUR-SERVICE-NAME.onrender.com`)

## Step 3: Update Your Google Drive Links

**Important**: Make sure you've updated your Google Drive links in `app.py` before deploying, or update them after deployment:

1. Edit `app.py` locally
2. Update the `drive_links` with your actual Google Drive folder URLs
3. Commit and push:
   ```bash
   git add app.py
   git commit -m "Update Google Drive links"
   git push
   ```
4. Render will automatically redeploy with the new changes

## Step 4: Custom Domain (Optional)

If you want a custom domain:

1. Go to your service on Render dashboard
2. Click **"Settings"** tab
3. Scroll to **"Custom Domains"**
4. Add your domain (e.g., `www.shreyakumari.com`)
5. Follow Render's DNS instructions

## Troubleshooting

### Build Fails
- Check build logs in Render dashboard
- Ensure `requirements.txt` has all dependencies
- Verify Python version compatibility

### App Crashes
- Check service logs in Render dashboard
- Verify `gunicorn` is in `requirements.txt`
- Ensure `app.py` has correct Flask app instance name

### 404 Errors
- Verify all files are committed to GitHub
- Check that `templates/` and `static/` folders are in the repo
- Ensure file paths are correct

### Google Drive Links Not Working
- Verify folders are shared as "Anyone with the link"
- Test links in incognito/private browser window
- Check that links are complete URLs (not just folder IDs)

## Free Tier Limitations

- **Spins down after 15 minutes** of inactivity (first request after spin-down takes ~30 seconds)
- **750 hours/month** of free usage
- **512 MB RAM**
- Perfect for portfolio sites!

## Need Help?

- Render Docs: https://render.com/docs
- Render Community: https://community.render.com

---

**Your portfolio will be live at: `https://YOUR-SERVICE-NAME.onrender.com`** 🚀
