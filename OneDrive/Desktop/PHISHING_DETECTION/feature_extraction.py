import pandas as pd

def extract(url):
    return {
        "length": len(url),
        "https": 1 if url.startswith("https") else 0,
        "dots": url.count("."),
        "hyphen": 1 if "-" in url else 0,
        "at": 1 if "@" in url else 0
    }

df = pd.read_csv("dataset/phishing_urls.csv")

features = df["url"].apply(extract)

feature_df = pd.DataFrame(features.tolist())
feature_df["label"] = df["label"]

feature_df.to_csv("dataset/features.csv", index=False)

print("Features generated")