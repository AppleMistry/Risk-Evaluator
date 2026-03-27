import pandas as pd


def main():
    df = pd.read_csv("data/annotated_feedback.csv")

    print("=== Dataset Preview ===")
    print(df.head(), "\n")

    print("=== Label Counts ===")
    print(df["label"].value_counts(), "\n")

    print("=== Needs Review ===")
    print("Total rows:", len(df))
    print("Needs review count:", df["needs_review"].sum())


if __name__ == "__main__":
    main()