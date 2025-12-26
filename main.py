# STEP 1: IMPORT LIBRARIES
from google_play_scraper import reviews
import pandas as pd
from collections import defaultdict


# STEP 2: FETCH REVIEWS FROM GOOGLE PLAY (SWIGGY)
print("Fetching reviews...")

result, _ = reviews(
    'in.swiggy.android',
    lang='en',
    country='in',
    count=2000
)

data = []
for r in result:
    data.append({
        "date": r['at'].date(),
        "text": r['content']
    })

df = pd.DataFrame(data)
df.to_csv("reviews.csv", index=False)

print("Reviews saved to reviews.csv")


# STEP 3: LOAD REVIEWS
df = pd.read_csv("reviews.csv")
df['date'] = pd.to_datetime(df['date'])


# STEP 4: GROUP REVIEWS BY DAY (DAILY BATCH)
grouped = df.groupby(df['date'].dt.date)
print("Total days of data:", len(grouped))


# STEP 5: SIMPLE TOPIC EXTRACTION FUNCTION
def extract_topic(text):
    text = text.lower()

    if "rude" in text or "behave" in text:
        return "Delivery partner rude"
    if "cold" in text or "stale" in text:
        return "Food quality issue"
    if "late" in text or "delay" in text:
        return "Delivery delay"
    if "map" in text or "location" in text:
        return "Maps not working"
    if "instamart" in text:
        return "Instamart related request"

    return "Other"


# STEP 6: COUNT TOPICS PER DAY
daily_topic_count = defaultdict(lambda: defaultdict(int))

for date, group in grouped:
    for review in group['text']:
        topic = extract_topic(review)
        daily_topic_count[topic][date] += 1


# STEP 7: CREATE T-30 TO T TREND REPORT
all_dates = sorted(df['date'].dt.date.unique())
last_30_days = all_dates[-30:]

rows = []

for topic, counts in daily_topic_count.items():
    row = {"Topic": topic}
    for d in last_30_days:
        row[str(d)] = counts.get(d, 0)
    rows.append(row)

trend_df = pd.DataFrame(rows)

# CREATE OUTPUT FOLDER IF NOT EXISTS
import os
os.makedirs("output", exist_ok=True)

trend_df.to_csv("output/trend_report.csv", index=False)

print("Trend report created in output/trend_report.csv")
