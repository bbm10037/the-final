# Google Drive Link Checker (No API Key Needed)

This is a simple Flask app that checks if Google Drive links are valid (publicly accessible).

## Features

- Paste multiple Google Drive links
- Detects whether the link is accessible or not
- No API key required

## How to Deploy on Railway

1. [Create a Railway account](https://railway.app/)
2. Click "New Project" > "Deploy from GitHub"
3. Connect your GitHub repo (with these files)
4. Set the build command to:

```
pip install -r requirements.txt
```

5. Set the start command to:

```
gunicorn app:app
```

6. Railway will assign a public URL to your app automatically.

## How to Deploy on Render

1. [Create a Render account](https://render.com/)
2. Click "New Web Service"
3. Connect your GitHub repo
4. Set:
   - Runtime: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. Click "Deploy"

---

Enjoy your hosted Google Drive link checker!
