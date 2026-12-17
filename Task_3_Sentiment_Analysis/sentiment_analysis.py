
import pandas as pd
import nltk
import matplotlib.pyplot as plt
import os

from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Download VADER lexicon
nltk.download("vader_lexicon", quiet=True)

# Set folder path
folder_path = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.join(folder_path, "Amazon_Reviews.csv")

# Read Amazon reviews
data = pd.read_csv(file_path, nrows=10000)

print("Dataset loaded successfully!")
print("Dataset Shape:", data.shape)

# Sentiment analyzer
sia = SentimentIntensityAnalyzer()

sentiments = []

for review in data["Text"]:
    score = sia.polarity_scores(str(review))

    if score["compound"] >= 0.05:
        sentiments.append("Positive")
    elif score["compound"] <= -0.05:
        sentiments.append("Negative")
    else:
        sentiments.append("Neutral")

# Add sentiment column
data["Sentiment"] = sentiments

# Create bar graph
result = data["Sentiment"].value_counts()

plt.figure(figsize=(8, 5))
result.plot(kind="bar")

plt.title("Amazon Reviews Sentiment Analysis")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(os.path.join(folder_path, "sentiment_graph.png"))
plt.close()

# Save result
data.to_csv(
    os.path.join(folder_path, "sentiment_result.csv"),
    index=False
)

print("\nSentiment Analysis Results:")
print(result)

print("\nTask 4 Completed Successfully!")
