# 🌍 AI Language Translator

An AI-powered Language Translator built using **Python** and **Streamlit**. This application translates text between **100+ languages** using Google Translate and provides a clean, modern interface with useful features such as language auto-detection, translation history, text-to-speech, and downloadable translations.

---

## 📌 Features

- 🌐 Translate text between 100+ languages
- 🔍 Auto Detect Source Language
- 🔄 Swap Source and Target Languages
- 📋 Copy translated text to clipboard
- ⬇️ Download translation as a `.txt` file
- 🔊 Listen to translated text using Text-to-Speech (TTS)
- 🕒 Translation History
- 🎨 Modern and responsive Streamlit interface

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Deep Translator
- Google Translate API (via deep-translator)
- gTTS (Google Text-to-Speech)
- streamlit-copy-to-clipboard

---

## 📂 Project Structure

```
AI_Language_Translator/
│
├── app.py                 # Main Streamlit application
├── translator.py          # Translation functions
├── requirements.txt       # Project dependencies
├── README.md              # Project documentation
└── .gitignore
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/codealpha_tasks.git
```

### 2. Navigate to the project

```bash
cd AI_Language_Translator
```

### 3. Create a virtual environment (Optional)

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

After running the command, open:

```
http://localhost:8501
```

---

## 📷 Application Features

- Select source language or use **Auto Detect**
- Choose the target language
- Enter text to translate
- View translated output instantly
- Copy translated text
- Download translation
- Listen to translated text
- View previous translations in the sidebar

---

## 📦 Requirements

- Python 3.10 or above
- Internet connection (required for Google Translate)

---

## 👨‍💻 Developed By

**Dipesh Ramji Dhebe**

B.Tech Computer Science & Engineering (AI & ML)

Marwadi University, Rajkot

---

## 📄 License

This project is developed for educational purposes as part of the **CodeAlpha Python Programming Internship**.