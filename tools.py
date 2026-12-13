import pandas as pd

df = pd.read_csv("clean_books.csv")
df["year"] = df["year"].astype("Int64")
df["num_pages"] = df["num_pages"].astype("Int64")

BOX_WORDS = r"boxed set|box set|collection|omnibus|complete works| / "
def search_books(author=None, title_contains=None, min_rating=None,
                 min_ratings_count=500, max_pages=None, min_pages=None,
                 year_from=None, year_to=None, language=None,
                 sort_by="average_rating", limit=5):
    r = df.copy()

    # نستبعد المجموعات الكاملة من النتائج
    r = r[~r["title"].str.contains(BOX_WORDS, case=False, regex=True)]

    if author:
        r = r[r["main_author"].str.contains(author, case=False, na=False)]
    if title_contains:
        r = r[r["title"].str.contains(title_contains, case=False, na=False)]
    if min_rating is not None:
        r = r[r["average_rating"] >= min_rating]
    if min_ratings_count is not None:
        r = r[r["ratings_count"] >= min_ratings_count]
    if max_pages is not None:
        r = r[r["num_pages"] <= max_pages]
    if min_pages is not None:
        r = r[r["num_pages"] >= min_pages]
    if year_from is not None:
        r = r[r["year"] >= year_from]
    if year_to is not None:
        r = r[r["year"] <= year_to]
    if language:
        r = r[r["language_code"] == language]

    r = r.sort_values(sort_by, ascending=False).head(limit)
    cols = ["title", "main_author", "average_rating", "num_pages", "year"]
    return r[cols].to_dict(orient="records")

if __name__ == "__main__":
    print("Stephen King, best rated:")
    for b in search_books(author="Stephen King"):
        print("  ", b)

    print("\nShort books (<200 pages), rating >= 4.2:")
    for b in search_books(max_pages=200, min_rating=4.2):
        print("  ", b)