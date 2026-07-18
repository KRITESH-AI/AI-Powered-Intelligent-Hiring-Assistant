from preprocessing.cleaner import load_and_clean_dataset

df = load_and_clean_dataset("data/resumes_dataset.jsonl")

print("=" * 60)
print("Dataset Loaded Successfully")
print("=" * 60)

print("Shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nCategory:")
print(df.loc[0, "Category"])

print("\nOriginal Text:\n")
print(df.loc[0, "Text"][:500])

print("\nCleaned Text:\n")
print(df.loc[0, "Clean_Text"][:500])