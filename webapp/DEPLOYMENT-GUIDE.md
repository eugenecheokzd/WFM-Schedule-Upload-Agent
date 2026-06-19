# Deployment Guide - No Coding Required! 🚀

This guide will help you deploy the WFM Scheduling Agents webapp so your team can access it via a URL.

**Time Required:** 15-20 minutes  
**Cost:** $0 (completely free)  
**Coding Required:** NONE!

---

## 📋 What You'll Need

1. **GitHub account** (free) - To store the code
2. **Streamlit Cloud account** (free) - To host the webapp
3. **This folder** - Everything is ready to deploy

---

## 🎯 Step-by-Step Instructions

### Step 1: Create GitHub Account (if you don't have one)

1. Go to: https://github.com/signup
2. Enter your email address
3. Create a password
4. Choose a username
5. Verify your email
6. ✅ **Done!**

---

### Step 2: Upload Your Code to GitHub

#### Option A: Using GitHub Desktop (Easiest - No Command Line!)

1. **Download GitHub Desktop**
   - Go to: https://desktop.github.com
   - Download and install

2. **Sign in to GitHub Desktop**
   - Open GitHub Desktop
   - Click "Sign in to GitHub.com"
   - Enter your GitHub credentials

3. **Create a new repository**
   - Click "File" → "New Repository"
   - Name: `wfm-scheduling-agents`
   - Description: `WFM Scheduling Agents Web App`
   - Local Path: Choose where to save
   - Click "Create Repository"

4. **Copy your files**
   - Copy everything from `/Users/eugenecheok/CSM Agent/Agents/` to the new repository folder
   - This includes:
     - `webapp/` folder (with app.py)
     - `shift-pattern-agent/` folder
     - `shift-upload-agent/` folder
     - All files and subfolders

5. **Commit and publish**
   - In GitHub Desktop, you'll see all files listed
   - In the bottom left:
     - Summary: `Initial commit`
     - Click "Commit to main"
   - Click "Publish repository"
   - ✅ Keep it **Private** (so only your team can access)
   - Click "Publish Repository"

6. ✅ **Done!** Your code is now on GitHub

#### Option B: Using GitHub Web Interface (Alternative)

1. Go to: https://github.com/new
2. Repository name: `wfm-scheduling-agents`
3. Description: `WFM Scheduling Agents Web App`
4. Select "Private"
5. Click "Create repository"
6. Click "uploading an existing file"
7. Drag the entire `Agents` folder
8. Click "Commit changes"

---

### Step 3: Create Streamlit Cloud Account

1. Go to: https://streamlit.io/cloud
2. Click "Sign up"
3. **Sign up with GitHub** (easiest way)
4. Authorize Streamlit to access your GitHub
5. ✅ **Done!**

---

### Step 4: Deploy Your App

1. **In Streamlit Cloud:**
   - Click "New app"

2. **Configure your app:**
   - **Repository:** Select `your-username/wfm-scheduling-agents`
   - **Branch:** `main`
   - **Main file path:** `webapp/app.py`
   - **App URL:** Choose a custom URL like `wfm-agents-zendesk`
     - Final URL will be: `https://wfm-agents-zendesk.streamlit.app`

3. **Advanced settings (click to expand):**
   - **Python version:** 3.9
   - **Secrets:** Leave empty for now

4. **Click "Deploy!"**

5. **Wait 2-3 minutes** while it deploys
   - You'll see logs scrolling
   - "Installing dependencies..."
   - "App is live!"

6. ✅ **Done!** Your app is now online!

---

### Step 5: Share with Your Team

1. **Get your app URL:**
   - Copy from Streamlit Cloud dashboard
   - Example: `https://wfm-agents-zendesk.streamlit.app`

2. **Share via:**
   - Email
   - Slack
   - Teams
   - Internal wiki

3. **Team access:**
   - ✅ No login required (if you keep the app public)
   - ✅ Works on any device with a browser
   - ✅ No installation needed

---

## 🔒 Making It Private (Optional)

If you want to restrict access to only your team:

1. **In Streamlit Cloud dashboard:**
   - Click on your app
   - Go to "Settings" → "Sharing"
   - Toggle "Require viewers to sign in"
   - Add team member emails

2. **Or use GitHub Private Repo:**
   - Your repo is already private
   - Only people you invite to GitHub can see the code
   - App is still publicly accessible unless you add sharing restrictions

---

## 🎨 Customization (Optional - No Coding!)

### Change App Title or Colors:

1. **Edit via GitHub Web:**
   - Go to your GitHub repository
   - Navigate to `webapp/app.py`
   - Click the pencil icon (Edit)
   - Find line 25: `page_title="WFM Scheduling Agents"`
   - Change the text
   - Scroll down, click "Commit changes"

2. **App will auto-update** in 1-2 minutes!

### Add Company Logo:

1. Upload logo image to GitHub (in webapp folder)
2. Edit `app.py` line 68:
   - Change the logo URL to your uploaded image path
3. Commit changes
4. App auto-updates!

---

## 🔄 Updating Your App

When you want to update the agents or webapp:

### Using GitHub Desktop:
1. Make changes to your local files
2. Open GitHub Desktop
3. You'll see changes listed
4. Enter commit message: "Updated pattern analysis"
5. Click "Commit to main"
6. Click "Push origin"
7. ✅ App auto-updates in 1-2 minutes!

### Using GitHub Web:
1. Go to your repository
2. Click on the file to edit
3. Click pencil icon
4. Make changes
5. Click "Commit changes"
6. ✅ App auto-updates!

---

## 📊 Monitoring Usage

### Streamlit Cloud Dashboard:
- **View logs:** See errors or issues
- **Check analytics:** See how many people are using it
- **Resource usage:** Monitor performance

### Access:
1. Go to: https://streamlit.io/cloud
2. Click on your app
3. View "Logs" tab for activity
4. View "Analytics" for usage stats

---

## ⚠️ Troubleshooting

### "App is not loading"
- **Check logs** in Streamlit Cloud dashboard
- Look for error messages
- Most common: Missing reference files

### "Cannot find agent names.csv"
**Solution:**
1. Make sure you uploaded the entire `Agents` folder structure:
   ```
   Agents/
   ├── webapp/
   │   └── app.py
   ├── shift-pattern-agent/
   │   └── shift_pattern_agent.py
   └── shift-upload-agent/
       ├── shift_upload_agent.py
       └── Input/
           ├── agent names.csv     ← Must be here!
           └── taskFieldKeys.csv   ← Must be here!
   ```

2. If files are missing:
   - Upload via GitHub web interface
   - Or use GitHub Desktop to sync

### "Module not found"
**Solution:**
1. Check `requirements.txt` is uploaded
2. Redeploy the app from Streamlit dashboard

### "App URL already taken"
**Solution:**
- Choose a different URL in deployment settings
- Try: `wfm-agents-yourname` or `zendesk-wfm-agents`

---

## 🎓 Video Tutorial

If you prefer video instructions:

1. **GitHub Desktop Tutorial:**
   - YouTube: Search "GitHub Desktop tutorial for beginners"
   - Official guide: https://docs.github.com/en/desktop

2. **Streamlit Cloud Tutorial:**
   - YouTube: Search "Deploy Streamlit app tutorial"
   - Official guide: https://docs.streamlit.io/streamlit-community-cloud/get-started

---

## 💰 Costs & Limits

### Completely Free Tier Includes:
- ✅ 1 private GitHub repository (unlimited public repos)
- ✅ 1 Streamlit Cloud app (can deploy more on paid tier)
- ✅ Unlimited viewers/users
- ✅ Auto-updates on code changes
- ✅ HTTPS security
- ✅ 1GB storage
- ✅ Reliable hosting

### If You Need More:
- **Streamlit Cloud Teams:** $250/month for 3 apps, priority support
- **GitHub Pro:** $4/month for unlimited private repos
- But honestly, **free tier is enough** for this use case!

---

## 🆘 Need Help?

### During Setup:
1. **Check the error message** in Streamlit Cloud logs
2. **Google the error** - Streamlit has great community support
3. **Ask in Streamlit Community Forum:** https://discuss.streamlit.io

### After Deployment:
1. **Share your app URL** with one person first (test it)
2. **Check logs** for any errors
3. **Monitor usage** to see if anyone encounters issues

---

## ✅ Deployment Checklist

Before sharing with your team, verify:

- [ ] App loads at the URL
- [ ] Both agents (Pattern Analyzer & Upload Converter) work
- [ ] File upload works
- [ ] Download buttons work
- [ ] Reference files (agent names.csv, taskFieldKeys.csv) are loaded
- [ ] Test with sample data from both agents
- [ ] URL is easy to remember and share

---

## 🎉 Success!

Once deployed, your team workflow will be:

1. **Bookmark the URL:** `https://your-app.streamlit.app`
2. **Visit in browser** (no installation needed)
3. **Upload schedule CSV**
4. **Click Process**
5. **Download results**
6. **Import to Zendesk WFM**

**No emails, no Slack messages for individual requests - completely self-service!**

---

## 📞 Quick Links

- **Streamlit Cloud:** https://streamlit.io/cloud
- **GitHub:** https://github.com
- **GitHub Desktop:** https://desktop.github.com
- **Streamlit Docs:** https://docs.streamlit.io
- **Community Forum:** https://discuss.streamlit.io

---

**Last Updated:** 2026-06-19  
**Estimated Setup Time:** 15-20 minutes  
**Difficulty:** Easy - No coding required!
