import pandas as pd


def main():
    df = pd.read_csv("data/annotated_feedback.csv")

    print("\n=== LABEL DISTRIBUTION ===")
    label_counts = df["label"].value_counts()
    print(label_counts)

    print("\n=== LABEL PERCENTAGES ===")
    label_percentages = (df["label"].value_counts(normalize=True) * 100).round(2)
    print(label_percentages)

    print("\n=== NEEDS REVIEW SUMMARY ===")
    needs_review_count = df["needs_review"].sum()
    total_count = len(df)
    print(f"Total rows: {total_count}")
    print(f"Needs review: {needs_review_count}")
    print(f"Percent needs review: {(needs_review_count / total_count * 100):.2f}%")

    print("\n=== ROWS MARKED FOR REVIEW ===")
    review_rows = df[df["needs_review"] == True]
    if len(review_rows) == 0:
        print("No rows marked for review.")
    else:
        print(review_rows[["id", "text", "label"]].to_string(index=False))

    print("\n=== POSSIBLE CLASS IMBALANCE CHECK ===")
    max_count = label_counts.max()
    min_count = label_counts.min()
    imbalance_ratio = round(max_count / min_count, 2) if min_count > 0 else "undefined"
    print(f"Largest class size: {max_count}")
    print(f"Smallest class size: {min_count}")
    print(f"Imbalance ratio (largest / smallest): {imbalance_ratio}")


if __name__ == "__main__":
    main()