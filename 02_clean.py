import pandas as pd

df = pd.read_csv("books.csv", on_bad_lines="skip")
df.columns = df.columns.str.strip()
print("Before:", len(df))

# 1) توحيد اللغة
df["language_code"] = df["language_code"].replace(
    {"en-US": "eng", "en-GB": "eng", "en-CA": "eng"}
)

# 2) تنظيف النصوص
for col in ["title", "authors", "publisher"]:
    df[col] = df[col].astype(str).str.strip().str.replace(r"\s+", " ", regex=True)

# 3) المؤلف الرئيسي
df["main_author"] = df["authors"].str.split("/").str[0].str.strip()

# 4) الأرقام والتواريخ
for col in ["average_rating", "num_pages", "ratings_count", "text_reviews_count"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["publication_date"] = pd.to_datetime(
    df["publication_date"], format="%m/%d/%Y", errors="coerce"
)
df["year"] = df["publication_date"].dt.year

# 5) القيم الصفرية المشبوهة
print("\nnum_pages == 0:", (df["num_pages"] == 0).sum())
print("ratings_count == 0:", (df["ratings_count"] == 0).sum())
print("average_rating == 0:", (df["average_rating"] == 0).sum())
print("bad dates:", df["publication_date"].isna().sum())

df["num_pages"] = df["num_pages"].replace(0, pd.NA)

# 6) إزالة التكرار
df = df.sort_values("ratings_count", ascending=False)
df = df.drop_duplicates(subset=["title", "main_author"], keep="first")
df = df.sort_values("bookID").reset_index(drop=True)

df.to_csv("clean_books.csv", index=False)

print("\nAfter:", len(df))
print(df[["title", "main_author", "average_rating", "num_pages", "year"]].head(8).to_string())
print("\nTop authors:\n", df["main_author"].value_counts().head(5))