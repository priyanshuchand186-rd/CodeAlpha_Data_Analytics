# Task 4: Sentiment Analysis using Python

## Project Overview
This project is part of my CodeAlpha Data Analytics Internship. The objective is to analyze Amazon customer reviews and classify them into Positive, Negative, and Neutral sentiments using Natural Language Processing (NLP).

## Dataset
- Dataset: Amazon_Reviews.csv
- Reviews Analyzed: 10,000
- Columns: 10

## Tools and Libraries
- Python
- Pandas
- NLTK
- VADER Sentiment Analyzer
- Matplotlib

## Methodology
1. Loaded Amazon customer reviews using Pandas.
2. Used VADER SentimentIntensityAnalyzer to calculate sentiment scores.
3. Classified reviews using compound score thresholds:
   - Positive: Compound score >= 0.05
   - Negative: Compound score <= -0.05
   - Neutral: Between -0.05 and 0.05
4. Created a bar chart to visualize sentiment distribution.
5. Exported the analyzed data into a CSV file.

## Results

| Sentiment | Number of Reviews | Percentage |
|---|---:|---:|
| Positive | 8,743 | 87.43% |
| Negative | 1,049 | 10.49% |
| Neutral | 208 | 2.08% |
| **Total** | **10,000** | **100%** |

## Key Findings
- Most reviews were classified as Positive.
- Negative reviews represented 10.49% of the analyzed dataset.
- Neutral reviews represented 2.08%.
- The dataset showed a higher proportion of positive sentiment.

## Output Files
- `sentiment_graph.png` – Bar chart showing sentiment distribution.
- `sentiment_result.csv` – Dataset with sentiment classifications.
- `sentiment_analysis.py` – Python source code.

## How to Run
1. Install the required libraries:
   `pip install pandas nltk matplotlib`
2. Keep `Amazon_Reviews.csv` in the same folder as the Python script.
3. Run:
   `python sentiment_analysis.py`

## Conclusion
This project helped me practice basic Natural Language Processing, sentiment classification, data analysis, and visualization using Python.