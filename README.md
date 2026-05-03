# Sentiment Analyzer 🎭

A Python-based NLP tool that analyzes the sentiment of user-input text and classifies it as **Positive**, **Negative**, or **Neutral**.

## 🔍 About

This project uses two NLP libraries to improve accuracy:
- **TextBlob** — best for long-form text and paragraphs
- **VADER** — best for short text, social media style input

The final sentiment is based on the average score of both libraries.

## 🛠️ Tech Stack

- Python
- TextBlob
- VADER (vaderSentiment)
- NLP (Natural Language Processing)

## ⚙️ Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/sentiment-analyzer.git

# Go into the directory
cd sentiment-analyzer

# Install required libraries
pip install textblob vaderSentiment
```

## ▶️ How to Run

```bash
python sentiment_analyzer.py
```

## 💻 Sample Output

```
==================================================
   SENTIMENT ANALYZER
   Built with TextBlob & VADER
==================================================
Type 'quit' to exit

Enter text to analyze: I love this project!

--- RESULTS ---
Sentiment     : Positive 😊
Average Score : 0.625
TextBlob      : 0.5
VADER         : Pos=0.66 | Neg=0.0 | Neu=0.34 | Compound=0.6588
------------------------------
```

## 📌 Features

- Dual-library approach for better accuracy
- Classifies text as Positive, Negative, or Neutral
- Displays detailed scores from both TextBlob and VADER
- Simple console-based interface

## 👩‍💻 Author

**Riya Yadav**  
[LinkedIn](https://www.linkedin.com/in/riya-yadav-1059ba256)
