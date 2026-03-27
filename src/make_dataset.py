import pandas as pd

annotated_rows = [
    {"id": 1, "text": "The app crashes every time I try to upload a profile picture.", "label": "bug_report", "needs_review": False},
    {"id": 2, "text": "Please add dark mode.", "label": "feature_request", "needs_review": False},
    {"id": 3, "text": "I was charged twice for my subscription.", "label": "billing_account", "needs_review": False},
    {"id": 4, "text": "Love the new design, it looks amazing.", "label": "praise", "needs_review": False},
    {"id": 5, "text": "Notifications are not working for me.", "label": "bug_report", "needs_review": False},
    {"id": 6, "text": "It would be great if I could export my data as a CSV.", "label": "feature_request", "needs_review": False},
    {"id": 7, "text": "My login link keeps expiring immediately.", "label": "bug_report", "needs_review": False},
    {"id": 8, "text": "The support team was super helpful, thank you.", "label": "praise", "needs_review": False},
    {"id": 9, "text": "I want a way to sort tasks by deadline.", "label": "feature_request", "needs_review": False},
    {"id": 10, "text": "I can't update my billing information.", "label": "billing_account", "needs_review": False},
    {"id": 11, "text": "This app is awesome.", "label": "praise", "needs_review": False},
    {"id": 12, "text": "Search is way too slow lately.", "label": "bug_report", "needs_review": True},
    {"id": 13, "text": "Please add a calendar view.", "label": "feature_request", "needs_review": False},
    {"id": 14, "text": "I don't understand how to change my password.", "label": "other", "needs_review": True},
    {"id": 15, "text": "The page freezes when I click save.", "label": "bug_report", "needs_review": False},
    {"id": 16, "text": "Thank you for making this so easy to use.", "label": "praise", "needs_review": False},
    {"id": 17, "text": "I think there should be a student discount.", "label": "feature_request", "needs_review": True},
    {"id": 18, "text": "The app logs me out randomly.", "label": "bug_report", "needs_review": False},
    {"id": 19, "text": "Can you support Google Calendar integration?", "label": "feature_request", "needs_review": False},
    {"id": 20, "text": "Why is my invoice amount different this month?", "label": "billing_account", "needs_review": True},
]

raw_rows = [{"id": row["id"], "text": row["text"]} for row in annotated_rows]

annotated_df = pd.DataFrame(annotated_rows)
raw_df = pd.DataFrame(raw_rows)

annotated_df.to_csv("data/annotated_feedback.csv", index=False)
raw_df.to_csv("data/raw_feedback.csv", index=False)

print("Created:")
print("- data/annotated_feedback.csv")
print("- data/raw_feedback.csv")