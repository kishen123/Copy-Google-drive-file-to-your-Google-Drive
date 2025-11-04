Perfect 👍 — here’s the updated version of your **GitHub description (README.md)** with an MIT License section at the end so others can freely use and share it while crediting you:

---

# 🧩 Google Drive Folder Copier

A simple and reliable tool to **copy entire Google Drive folders (including nested subfolders and files)** between drives — without manually downloading and re-uploading.

This repository contains **two versions** of the tool:

1. **`drive_copier_colab.py`** → Google Colab–ready version with a simple UI (input boxes + “Start Copy” button).
2. **`drive_copier_cli.py`** → Command-line version for local or server use with Google OAuth authentication.

---

## 🚀 Features

✅ Copy complete folders between Google Drives (supports Shared Drives).
✅ Preserve subfolder structure.
✅ Works with large folders (uses Google Drive API pagination).
✅ Automatically skips duplicates.
✅ Simple and secure authentication.
✅ No third-party dependencies beyond official Google API libraries.

---

## 🧠 How It Works

Both scripts use the official **Google Drive API v3** to:

* Authenticate the user (via Colab or OAuth flow).
* Read all files and subfolders from the **source folder**.
* Create corresponding folders inside the **destination folder**.
* Copy all items recursively while keeping the original structure intact.

---

## ⚙️ Requirements

### For Colab Version

No setup needed — just open in Colab and run:

```bash
!python drive_copier_colab.py
```

You’ll get two input boxes:

* 📂 Source folder link
* 📁 Destination folder link

Then click **🚀 Start Copy**.

---

### For CLI Version

1. Install dependencies:

   ```bash
   pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client tqdm
   ```
2. Download your **Google API credentials** from [Google Cloud Console → APIs & Services → Credentials](https://console.cloud.google.com/apis/credentials).
   Save them as `credentials.json` in the same directory.
3. Run the script:

   ```bash
   python drive_copier_cli.py
   ```
4. It will open a browser window for Google sign-in the first time and store `token.pkl` for future use.

---

## 🧩 Example Usage

```text
Enter SOURCE folder link: https://drive.google.com/drive/folders/xxxxxxxxxxxxxxxxxxxx
Enter DESTINATION folder link: https://drive.google.com/drive/folders/yyyyyyyyyyyyyyyyyy

Copying files...
✅ Done. Files copied: 248, Folders created: 37
```

---

## 🧱 File Structure

```
drive_copier_tools/
├── drive_copier_colab.py    # For use in Google Colab
├── drive_copier_cli.py      # For local/terminal use
```

---

## 🛠 Credits

Developed by **Kishen Verma** with assistance from ChatGPT (OpenAI).
Designed to help creators and teams efficiently back up or migrate large Google Drive folders.

---

## 📄 License

MIT License

Copyright (c) 2025 Kishen Verma

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the “Software”), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

---
