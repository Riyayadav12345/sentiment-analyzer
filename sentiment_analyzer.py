from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def analyze_sentiment(text):
    """
    Analyzes sentiment of input text using TextBlob and VADER.
    - TextBlob: best for long-form text
    - VADER: best for short text / social media style input
    """

    # VADER Analysis
    vader_analyzer = SentimentIntensityAnalyzer()
    vader_scores = vader_analyzer.polarity_scores(text)
    compound = vader_scores['compound']

    # TextBlob Analysis
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    # Final classification based on average of both
    avg_score = (compound + polarity) / 2

    if avg_score >= 0.05:
        sentiment = "Positive 😊"
    elif avg_score <= -0.05:
        sentiment = "Negative 😞"
    else:
        sentiment = "Neutral 😐"

    return sentiment, round(avg_score, 3), vader_scores, round(polarity, 3)


def main():
    print("=" * 50)
    print("   SENTIMENT ANALYZER")
    print("   Built with TextBlob & VADER")
    print("=" * 50)
    print("Type 'quit' to exit\n")

    while True:
        text = input("Enter text to analyze: ").strip()

        if text.lower() == 'quit':
            print("Goodbye!")
            break

        if not text:
            print("Please enter some text.\n")
            continue

        sentiment, avg_score, vader_scores, tb_polarity = analyze_sentiment(text)

        print("\n--- RESULTS ---")
        print(f"Sentiment     : {sentiment}")
        print(f"Average Score : {avg_score}")
        print(f"TextBlob      : {tb_polarity}")
        print(f"VADER         : Pos={vader_scores['pos']} | Neg={vader_scores['neg']} | Neu={vader_scores['neu']} | Compound={vader_scores['compound']}")
        print("-" * 30 + "\n")


if __name__ == "__main__":
    main()
