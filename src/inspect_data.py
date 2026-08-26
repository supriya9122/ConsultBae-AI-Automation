import pandas as pd

naukri = pd.read_csv("data/source1_naukri_applicants.csv")
gig = pd.read_csv("data/source2_gig_workers.csv")
cbnexus = pd.read_csv("data/source3_cbnexus_contacts.csv")

print("Naukri:", naukri.shape)
print("Gig:", gig.shape)
print("CBNexus:", cbnexus.shape)

#python se pooch rhe h ki code mai kitni khali value h 
 
print("\nNaukri missing values:")
print(naukri.isnull().sum())

print("\nGig missing values:")
print(gig.isnull().sum())

print("\nCBNexus missing values:")
print(cbnexus.isnull().sum())

# Paet11 Jis row mein ek bhi information nahi hai, us row ko hata do.

gig = gig.dropna(how="all")

# Part12 humein check karna hai ki remove hone ke baad Gig mein kitni rows bachin.

print("Gig rows after removing blank rows:", gig.shape)

#Part13 Header duplicate remove , Jiska Name exactly Name hai, woh actual person nahi hai. Usko remove karo.

cbnexus = cbnexus[
    cbnexus["Name"].str.strip().str.lower() != "name"
]

print("CBNexus rows after removing header row:", cbnexus.shape)

#machine ko cleaning ka rule sikhao

def clean_name(name):
    if pd.isna(name):
        return None

    name = str(name).strip().lower()
    name = " ".join(name.split())

    return name

#woh rule teen files par lagao

naukri["clean_name"] = naukri["Full Name"].apply(clean_name)
gig["clean_name"] = gig["worker_name"].apply(clean_name)
cbnexus["clean_name"] = cbnexus["Name"].apply(clean_name)


# ye janne ke liye ki name small leteer mai hua ya nhi 

print("\nClean Naukri names:")
print(naukri[["Full Name", "clean_name"]].head())

print("\nClean Gig names:")
print(gig[["worker_name", "clean_name"]].head())

print("\nClean CBNexus names:")
print(cbnexus[["Name", "clean_name"]].head())

#Email ke aage-peeche agar extra space hai toh hatao, aur capital letters ko small letters mein badal do.

def clean_email(email):
    if pd.isna(email):
        return None

    return str(email).strip().lower()

naukri["clean_email"] = naukri["Email"].apply(clean_email)
gig["clean_email"] = gig["email_id"].apply(clean_email)

#RESULT

print("\nClean Naukri emails:")
print(naukri[["Email", "clean_email"]].head())

print("\nClean Gig emails:")
print(gig[["email_id", "clean_email"]].head())


import re

def clean_phone(phone):
    if pd.isna(phone):
        return None

    digits = re.sub(r"\D", "", str(phone))

    if digits.startswith("91") and len(digits) == 12:
        digits = digits[2:]

    return digits


naukri["clean_phone"] = naukri["Phone"].apply(clean_phone)

gig["clean_phone"] = None

cbnexus["clean_phone"] = cbnexus["Phone Number"].apply(clean_phone)

#RESULT

print("\nClean Naukri phones:")
print(naukri[["Phone", "clean_phone"]].head())

print("\nClean CBNexus phones:")
print(cbnexus[["Phone Number", "clean_phone"]].head())

#Pehle city ko small letters mein karo. Phir agar city ka koi known alternate naam hai, toh standard naam use karo.

def clean_city(city):
    if pd.isna(city):
        return None

    city = str(city).strip().lower()

    city_mapping = {
        "gurgaon": "gurugram",
        "new delhi": "delhi",
        "delhi ncr": "delhi",
        "bangalore": "bengaluru"
    }

    return city_mapping.get(city, city)


naukri["clean_city"] = naukri["City"].apply(clean_city)

gig["clean_city"] = gig["location"].apply(clean_city)

cbnexus["clean_city"] = cbnexus["City"].apply(clean_city)

#RESULT

print("\nClean Naukri cities:")
print(naukri[["City", "clean_city"]].head())

print("\nClean Gig cities:")
print(gig[["location", "clean_city"]].head())

print("\nClean CBNexus cities:")
print(cbnexus[["City", "clean_city"]].head())












#Bhai, mujhe Naukri ke first 10 records dikhao aur original value ke saath cleaned value bhi dikhao.

print("\n===== CLEANED NAUKRI DATA =====")
print(naukri[["Full Name", "clean_name", "Email", "clean_email", "Phone", "clean_phone", "City", "clean_city"]].head(10))

#Jin logon ka cleaned email same hai, mujhe woh sab dikhao."

print("\n===== DUPLICATE EMAILS IN NAUKRI =====")

duplicate_emails = naukri[
    naukri["clean_email"].notna() &
    naukri["clean_email"].duplicated(keep=False)
]

print(duplicate_emails[
    ["Full Name", "clean_name", "clean_email", "clean_phone"]
].sort_values("clean_email"))

#"Bhai, jis phone number ka use ek se zyada logon ke record mein hua hai, woh mujhe dikha."

print("\n===== DUPLICATE PHONES IN NAUKRI =====")

duplicate_phones = naukri[
    naukri["clean_phone"].notna() &
    naukri["clean_phone"].duplicated(keep=False)
]

print(duplicate_phones[
    ["Full Name", "clean_name", "clean_email", "clean_phone", "clean_city"]
].sort_values("clean_phone"))

#"Kya same naam wale aur bhi records hain?"

print("\n===== DUPLICATE NAMES IN NAUKRI =====")

duplicate_names = naukri[
    naukri["clean_name"].notna() &
    naukri["clean_name"].duplicated(keep=False)
]

print(duplicate_names[
    ["Full Name", "clean_name", "clean_email", "clean_phone", "clean_city"]
].sort_values("clean_name"))

#MISSING EMAILS IN NAUKRI 


print("\n===== MISSING EMAILS IN NAUKRI =====")

missing_email = naukri[naukri["clean_email"].isna()]

print(missing_email[
    ["Full Name", "clean_name", "clean_phone", "clean_city"]
])


print("\n===== MISSING PHONES IN NAUKRI =====")

missing_phone = naukri[naukri["clean_phone"].isna()]

print(missing_phone[
    ["Full Name", "clean_name", "clean_email", "clean_city"]
])


print("\n===== UNIQUE CITIES IN NAUKRI =====")

print(
    naukri["clean_city"]
    .value_counts(dropna=False)
)


#GIg mai Blank row htane ke baad bhi kisi particular column mein koi value missing hai kya?

print("\n===== MISSING VALUES IN GIG WORKERS =====")

print(gig.isna().sum())

#Ab hum Gig Workers ke duplicate emails check karenge.

print("\n===== DUPLICATE EMAILS IN GIG WORKERS =====")

duplicate_gig_emails = gig[
    gig["clean_email"].notna() &
    gig["clean_email"].duplicated(keep=False)
]

print(duplicate_gig_emails[
    ["worker_name", "clean_name", "clean_email", "clean_city", "status"]
].sort_values("clean_email"))

#Kya same naam ke multiple Gig Workers hain?

print("\n===== DUPLICATE NAMES IN GIG WORKERS =====")

duplicate_gig_names = gig[
    gig["clean_name"].notna() &
    gig["clean_name"].duplicated(keep=False)
]

print(duplicate_gig_names[
    ["worker_name", "clean_name", "clean_email", "clean_city", "status"]
].sort_values("clean_name"))

#unique status value

print("\n===== UNIQUE STATUS VALUES IN GIG WORKERS =====")

print(
    gig["status"]
    .value_counts(dropna=False)
)

#Jis row mein Status = Pune hai, us row mein baaki columns kya hain?

print("\n===== SUSPICIOUS STATUS: PUNE =====")

print(
    gig[gig["status"].str.strip().str.lower() == "pune"]
)


print("\n===== FULL SUSPICIOUS ROW =====")

pd.set_option("display.max_columns", None)

print(
    gig.loc[
        gig["status"].str.strip().str.lower() == "pune"
    ].to_string(index=False)
)

#Agar email_id ke andar actually skills hain, jaise "react, javascript, mysql", toh samjho ye malformed row hai.

print("\n===== MALFORMED GIG ROWS =====")

malformed_rows = gig[
    gig["email_id"].str.contains(",", na=False)
]

print(
    malformed_rows[
        ["email_id", "worker_name", "rate", "location", "status", "skill_tags"]
    ].to_string(index=False)
)

#Ab humne confirm kar liya ki sirf Isha wali 1 row malformed hai. Aur ab hum repair kar sakte hain.

print("\n===== REPAIRING MALFORMED GIG ROW =====")

mask = gig["email_id"].str.contains(",", na=False)

old_email = gig.loc[mask, "worker_name"]
old_name = gig.loc[mask, "rate"]
old_rate = gig.loc[mask, "location"]
old_city = gig.loc[mask, "status"]
old_status = gig.loc[mask, "skill_tags"]
old_skills = gig.loc[mask, "email_id"]

gig.loc[mask, "email_id"] = old_email
gig.loc[mask, "worker_name"] = old_name
gig.loc[mask, "rate"] = old_rate
gig.loc[mask, "location"] = old_city
gig.loc[mask, "status"] = old_status
gig.loc[mask, "skill_tags"] = old_skills

#"Isha Chopra wali row mujhe dobara dikhao, aur saare columns clearly dikhao."

print("\n===== REPAIRED ISHA ROW =====")

print(
    gig[
        gig["email_id"].str.contains(
            "ISHA.CHOPRA95", case=False, na=False
        )
    ][
        ["email_id", "worker_name", "rate", "location", "status", "skill_tags"]
    ].to_string(index=False)
)

#Ab humein verify karna hai ki repair ke baad Gig Workers mein aur koi malformed email row toh nahi bachi.


print("\n===== MALFORMED EMAIL CHECK AFTER REPAIR =====")

malformed_after_repair = gig[
    gig["email_id"].str.contains(",", na=False)
]

print(
    malformed_after_repair[
        ["email_id", "worker_name", "rate", "location", "status", "skill_tags"]
    ].to_string(index=False)
)

#CBNexus ke har column mein kitni values missing hain?"

print("\n===== MISSING VALUES IN CBNEXUS =====")

print(cbnexus.isna().sum())

#Kya same phone number multiple CBNexus records mein hai?

print("\n===== DUPLICATE PHONES IN CBNEXUS =====")

duplicate_cbnexus_phones = cbnexus[
    cbnexus["clean_phone"].notna() &
    cbnexus["clean_phone"].duplicated(keep=False)
]

print(
    duplicate_cbnexus_phones[
        ["Name", "clean_name", "clean_phone", "City", "Verified"]
    ].sort_values("clean_phone").to_string(index=False)
)

print("\n===== DUPLICATE NAMES IN CBNEXUS =====")

duplicate_cbnexus_names = cbnexus[
    cbnexus["clean_name"].notna() &
    cbnexus["clean_name"].duplicated(keep=False)
]

print(
    duplicate_cbnexus_names[
        ["Name", "clean_name", "clean_phone", "City", "Verified"]
    ].sort_values("clean_name").to_string(index=False)
)
#Arjun Mehta ke dono records ko separate rakhenge.


print("\n===== UNIQUE CITIES IN CBNEXUS =====")

print(
    cbnexus["City"]
    .value_counts(dropna=False)
)

#Pehle sirf capitalization/extra spaces normalize karenge. Safe approach

print("\n===== NORMALIZED CITIES IN CBNEXUS =====")

cbnexus["clean_city"] = (
    cbnexus["City"]
    .astype(str)
    .str.strip()
    .str.lower()
)

print(
    cbnexus["clean_city"]
    .value_counts(dropna=False)
)

print("\n===== CBNEXUS PHONE VALUES =====")

print(
    cbnexus[
        ["Name", "Phone Number", "clean_phone"]
    ].head(10).to_string(index=False)
)


print("\n===== CBNEXUS PHONE UNIQUENESS =====")

print("Total CBNexus records:", len(cbnexus))
print("Unique clean phones:", cbnexus["clean_phone"].nunique())

print("\n===== FINAL RECORD COUNTS BEFORE MATCHING =====")

print("Naukri records:", len(naukri))
print("Gig Workers records:", len(gig))
print("CBNexus records:", len(cbnexus))

#"Naukri ke emails aur Gig Workers ke emails ki list compare karo. Jo email dono jagah same hai, mujhe batao."

print("\n===== NAUKRI ↔ GIG EMAIL MATCHES =====")

naukri_emails = set(naukri["clean_email"].dropna())
gig_emails = set(gig["clean_email"].dropna())

common_emails = naukri_emails.intersection(gig_emails)

print("Matching emails:", len(common_emails))
print(sorted(common_emails))

#Jo 15 emails dono files mein same hain, unko side-by-side dikhao.

print("\n===== VERIFY NAUKRI ↔ GIG EMAIL MATCHES =====")

email_matches = naukri.merge(
    gig,
    on="clean_email",
    how="inner",
    suffixes=("_naukri", "_gig")
)

print(
    email_matches[
        [
            "Full Name",
            "worker_name",
            "clean_email",
            "clean_city_naukri",
            "clean_city_gig"
        ]
    ].to_string(index=False)
)

#Ab hum Naukri aur CBNexus ke beech exact phone matches dekhenge.

print("\n===== NAUKRI ↔ CBNEXUS PHONE MATCHES =====")

naukri_phones = set(naukri["clean_phone"].dropna())
cbnexus_phones = set(cbnexus["clean_phone"].dropna())

common_phones = naukri_phones.intersection(cbnexus_phones)

print("Matching phones:", len(common_phones))
print(sorted(common_phones))