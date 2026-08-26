import pandas as pd
import re

naukri = pd.read_csv("data/source1_naukri_applicants.csv")
gig = pd.read_csv("data/source2_gig_workers.csv")
cbnexus = pd.read_csv("data/source3_cbnexus_contacts.csv")

print("\n===== FILE SHAPES =====")
print("Naukri:", naukri.shape)
print("Gig:", gig.shape)
print("CBNexus:", cbnexus.shape)

print("\n===== MISSING VALUES =====")
print("\nNAUKRI")
print(naukri.isna().sum())

print("\nGIG")
print(gig.isna().sum())

print("\nCBNEXUS")
print(cbnexus.isna().sum())

print("\n===== DUPLICATES =====")

print("\nNaukri duplicate emails:")
print(naukri["Email"].duplicated(keep=False).sum())

print("\nCBNexus duplicate phones:")
print(cbnexus["Phone Number"].duplicated(keep=False).sum())

print("\n===== GIG STATUS VALUES =====")
print(gig["status"].value_counts(dropna=False))

print("\n===== GIG EMAIL VALUES WITH POSSIBLE MALFORMATION =====")
for i, value in gig["email_id"].items():
    if pd.notna(value) and "@" not in str(value):
        print(i, repr(value))

print("\n===== POSSIBLE HEADER ROWS =====")

for name, df in [
    ("Naukri", naukri),
    ("Gig", gig),
    ("CBNexus", cbnexus)
]:
    for i, row in df.iterrows():
        values = " ".join(str(x).lower() for x in row.tolist())
        if "name" in values and "phone" in values:
            print(name, "row", i, row.tolist())