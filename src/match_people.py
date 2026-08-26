#Mere 3 CSV files uthao aur Python mein kholo."

import pandas as pd
import re

naukri = pd.read_csv("data/source1_naukri_applicants.csv")
gig = pd.read_csv("data/source2_gig_workers.csv")
cbnexus = pd.read_csv("data/source3_cbnexus_contacts.csv")

print("Naukri:", naukri.shape)
print("Gig:", gig.shape)
print("CBNexus:", cbnexus.shape)

def clean_name(value):
    if pd.isna(value):
        return None

    return " ".join(str(value).strip().lower().split())


naukri["clean_name"] = naukri["Full Name"].apply(clean_name)

gig["clean_name"] = gig["worker_name"].apply(clean_name)

cbnexus["clean_name"] = cbnexus["Name"].apply(clean_name)

print("\nNaukri names:")
print(naukri[["Full Name", "clean_name"]].head())

print("\nGig names:")
print(gig[["worker_name", "clean_name"]].head())

print("\nCBNexus names:")
print(cbnexus[["Name", "clean_name"]].head())


def clean_name(value):
    if pd.isna(value):
        return None
    return " ".join(str(value).strip().lower().split())


naukri["clean_name"] = naukri["Full Name"].apply(clean_name)
gig["clean_name"] = gig["worker_name"].apply(clean_name)
cbnexus["clean_name"] = cbnexus["Name"].apply(clean_name)

print(naukri[["Full Name", "clean_name"]].head())
print(gig[["worker_name", "clean_name"]].head())
print(cbnexus[["Name", "clean_name"]].head())


def clean_email(value):
    if pd.isna(value):
        return None
    return str(value).strip().lower()


def clean_phone(value):
    if pd.isna(value):
        return None

    digits = re.sub(r"\D", "", str(value))

    if digits.startswith("91") and len(digits) == 12:
        digits = digits[2:]

    return digits


def clean_city(value):
    if pd.isna(value):
        return None

    city = " ".join(str(value).strip().lower().split())

    city_mapping = {
        "gurgaon": "gurugram",
        "bangalore": "bengaluru",
        "new delhi": "delhi"
    }

    return city_mapping.get(city, city)


naukri["clean_email"] = naukri["Email"].apply(clean_email)
gig["clean_email"] = gig["email_id"].apply(clean_email)

naukri["clean_phone"] = naukri["Phone"].apply(clean_phone)
cbnexus["clean_phone"] = cbnexus["Phone Number"].apply(clean_phone)

naukri["clean_city"] = naukri["City"].apply(clean_city)
gig["clean_city"] = gig["location"].apply(clean_city)
cbnexus["clean_city"] = cbnexus["City"].apply(clean_city)

print("Cleaning complete!")

#Ab matching + Person ID.

people = []

for _, row in naukri.iterrows():
    people.append({
        "person_id": f"P{len(people)+1:04d}",
        "name": row["Full Name"],
        "email": row["Email"],
        "phone": row["Phone"],
        "city": row["City"],
        "experience_years": row["Experience (Years)"],
        "current_ctc": row["Current CTC"],
        "rate": None,
        "status": None,
        "skills": row["Skills"],
        "verified": None,
        "projects_completed": None,
        "clean_name": row["clean_name"],
        "clean_email": row["clean_email"],
        "clean_phone": row["clean_phone"],
        "clean_city": row["clean_city"]
    })

people_df = pd.DataFrame(people)

print("Naukri master records:", len(people_df))

#Ab Gig + CBNexus matching karte hain.

def find_match(row, people_df):
    # Email match
    if row["clean_email"]:
        matches = people_df[
            people_df["clean_email"] == row["clean_email"]
        ]
        if len(matches) == 1:
            return matches.iloc[0]["person_id"]

    # Name + City match
    if row["clean_name"] and row["clean_city"]:
        matches = people_df[
            (people_df["clean_name"] == row["clean_name"]) &
            (people_df["clean_city"] == row["clean_city"])
        ]
        if len(matches) == 1:
            return matches.iloc[0]["person_id"]

    return None

gig_matches = []

for _, row in gig.iterrows():
    person_id = find_match(row, people_df)

    gig_matches.append({
        "person_id": person_id,
        "email_id": row["email_id"],
        "worker_name": row["worker_name"],
        "rate": row["rate"],
        "location": row["location"],
        "status": row["status"],
        "skill_tags": row["skill_tags"]
    })

gig_matches_df = pd.DataFrame(gig_matches)

print("Gig matched:", gig_matches_df["person_id"].notna().sum())
print("Gig unmatched:", gig_matches_df["person_id"].isna().sum())

cbnexus_matches = []

for _, row in cbnexus.iterrows():
    person_id = None

    # Phone match
    if pd.notna(row["clean_phone"]):
        matches = people_df[
            people_df["clean_phone"] == row["clean_phone"]
        ]
        if len(matches) == 1:
            person_id = matches.iloc[0]["person_id"]

    # Name + City match
    if person_id is None and pd.notna(row["clean_name"]) and pd.notna(row["clean_city"]):
        matches = people_df[
            (people_df["clean_name"] == row["clean_name"]) &
            (people_df["clean_city"] == row["clean_city"])
        ]
        if len(matches) == 1:
            person_id = matches.iloc[0]["person_id"]

    cbnexus_matches.append({
        "person_id": person_id,
        "Name": row["Name"],
        "Phone Number": row["Phone Number"],
        "City": row["City"],
        "Verified": row["Verified"],
        "Projects Completed": row["Projects Completed"]
    })

cbnexus_matches_df = pd.DataFrame(cbnexus_matches)

print("CBNexus matched:", cbnexus_matches_df["person_id"].notna().sum())
print("CBNexus unmatched:", cbnexus_matches_df["person_id"].isna().sum())

# Add Gig information to matched people
for _, row in gig_matches_df.iterrows():
    if pd.notna(row["person_id"]):
        idx = people_df.index[
            people_df["person_id"] == row["person_id"]
        ]

        if len(idx) == 1:
            people_df.loc[idx[0], "rate"] = row["rate"]
            people_df.loc[idx[0], "status"] = row["status"]

# Add CBNexus information to matched people
for _, row in cbnexus_matches_df.iterrows():
    if pd.notna(row["person_id"]):
        idx = people_df.index[
            people_df["person_id"] == row["person_id"]
        ]

        if len(idx) == 1:
            people_df.loc[idx[0], "verified"] = row["Verified"]
            people_df.loc[idx[0], "projects_completed"] = row["Projects Completed"]


# Create database
import sqlite3

conn = sqlite3.connect("database/consultbae.db")

people_df.to_sql(
    "people",
    conn,
    if_exists="replace",
    index=False
)

gig_matches_df.to_sql(
    "gig_source_records",
    conn,
    if_exists="replace",
    index=False
)

cbnexus_matches_df.to_sql(
    "cbnexus_source_records",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("DATABASE CREATED SUCCESSFULLY!")
print("Total people:", len(people_df))

conn = sqlite3.connect("database/consultbae.db")

print("\nTables:")
print(pd.read_sql(
    "SELECT name FROM sqlite_master WHERE type='table'",
    conn
))

print("\nPeople count:")
print(pd.read_sql(
    "SELECT COUNT(*) AS total FROM people",
    conn
))

print("\nGig source records:")
print(pd.read_sql(
    "SELECT COUNT(*) AS total FROM gig_source_records",
    conn
))

print("\nCBNexus source records:")
print(pd.read_sql(
    "SELECT COUNT(*) AS total FROM cbnexus_source_records",
    conn
))

conn.close()

# Add unmatched Gig people
for _, row in gig_matches_df[gig_matches_df["person_id"].isna()].iterrows():
    new_id = f"P{len(people_df)+1:04d}"

    new_person = {
        "person_id": new_id,
        "name": row["worker_name"],
        "email": row["email_id"],
        "phone": None,
        "city": row["location"],
        "experience_years": None,
        "current_ctc": None,
        "rate": row["rate"],
        "status": row["status"],
        "skills": row["skill_tags"],
        "verified": None,
        "projects_completed": None,
        "clean_name": clean_name(row["worker_name"]),
        "clean_email": clean_email(row["email_id"]),
        "clean_phone": None,
        "clean_city": clean_city(row["location"])
    }

    people_df = pd.concat(
        [people_df, pd.DataFrame([new_person])],
        ignore_index=True
    )

# Add unmatched CBNexus people
for _, row in cbnexus_matches_df[cbnexus_matches_df["person_id"].isna()].iterrows():
    new_id = f"P{len(people_df)+1:04d}"

    new_person = {
        "person_id": new_id,
        "name": row["Name"],
        "email": None,
        "phone": row["Phone Number"],
        "city": row["City"],
        "experience_years": None,
        "current_ctc": None,
        "rate": None,
        "status": None,
        "skills": None,
        "verified": row["Verified"],
        "projects_completed": row["Projects Completed"],
        "clean_name": clean_name(row["Name"]),
        "clean_email": None,
        "clean_phone": clean_phone(row["Phone Number"]),
        "clean_city": clean_city(row["City"])
    }

    people_df = pd.concat(
        [people_df, pd.DataFrame([new_person])],
        ignore_index=True
    )

# Save updated people table
conn = sqlite3.connect("database/consultbae.db")

people_df.to_sql(
    "people",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("FINAL PEOPLE:", len(people_df))