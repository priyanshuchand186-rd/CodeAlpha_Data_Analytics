import pandas as pd
import nltk 
import matplotlib.pyplot as plt
import os

from nltk.sentiment.vader import SentimentIntensityAnalyzer

nltk. download("vader_lexicon")

# Read Amazon reviews
folder_path = os.path.dirname(os.path.abspath(__file__))

file_path = os.path.join(folder_path, "Amazon_Reviews.csv")

data = pd.read_csv(file_path, nrows=10000)

# Setiment analyzer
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

# Add sentiments columns
data["Sentiment"] = sentiments

# Create bar graph

result = data["Sentiment"].value_counts()
result.plot(kind="bar")

plt.title("Amazon Reviews Sentiment Analysis")
plt.xlabel("Sentiment")
plt.ylabel("Number of Reviews")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("sentiment_graph.png")
plt.show()


# Save result
data.to_csv("sentiment_result.csv",index=False)

print("Task 4 Completed Successfully!")