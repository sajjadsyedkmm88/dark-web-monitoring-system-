import pandas as pd

KEYWORDS = [
    "Microsoft",
    "OpenAI",
    "Phishing",
    "Ransomware",
    "Data Breach",
    "University"
]

def monitor_threats():

    try:
        data = pd.read_csv("data/sample_feed.csv")

        alerts = []

        for _, row in data.iterrows():

            title = row["title"]

            for keyword in KEYWORDS:

                if keyword.lower() in title.lower():

                    alerts.append({
                        "keyword": keyword,
                        "title": title,
                        "source": row["source"],
                        "date": row["date"]
                    })

        return alerts

    except Exception as e:
        print("Error:", e)
        return []

if __name__ == "__main__":

    results = monitor_threats()

    for alert in results:
        print(alert)