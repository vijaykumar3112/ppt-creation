# 📤 How to Upload to GitHub

## 🎯 Target Repository
**URL:** [https://github.com/vijaykumar3112/ppt-creation](https://github.com/vijaykumar3112/ppt-creation)

---

## 🛠️ Method 1: Git Command Line (Recommended)

Since `git` is likely not installed on your system, you must install it first.

### 1. Install Git
1. Download **Git for Windows**: [Click here to download](https://git-scm.com/download/win)
2. Run the installer and click "Next" through all options (default settings are fine).
3. **IMPORTANT:** After installing, you must restart your terminal or computer.

### 2. Open Terminal
1. Open your terminal (PowerShell or Command Prompt).
2. Navigate to your project folder:
   ```bash
   cd C:\Users\racha\.gemini\antigravity\scratch\learning-outcomes-slide
   ```

### 3. Run Git Commands
Copy and paste these commands one by one:

```bash
# Initialize a new git repository
git init

# Add all files to staging
git add .

# Commit your files
git commit -m "Initial commit of SmartRecruit AI Pro"

# Link to your GitHub repository
git remote add origin https://github.com/vijaykumar3112/ppt-creation.git

# Push your files to GitHub
# Note: It might ask for your GitHub username and password/token
git push -u origin main
```

> **Troubleshooting:**
> If `git push` fails because the "remote origin already exists", run:
> `git remote set-url origin https://github.com/vijaykumar3112/ppt-creation.git`

---

## � Method 2: Web Upload (Drag & Drop)

If you don't want to install Git, use this method.

1.  **Open your repository:** [https://github.com/vijaykumar3112/ppt-creation](https://github.com/vijaykumar3112/ppt-creation)
2.  Click **"Add file"** > **"Upload files"**.
3.  **Drag and drop** all files from your folder to the web page.
4.  Commit changes.

---

## 📁 Project Folder Location
`C:\Users\racha\.gemini\antigravity\scratch\learning-outcomes-slide`
