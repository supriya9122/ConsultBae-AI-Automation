# Data Issues Report

## 1. Missing Values

### Naukri
No missing values were found.

### Gig Workers
One missing value was found in each of these columns:
- email_id
- worker_name
- rate
- location
- status
- skill_tags

### CBNexus
No missing values were found.

### Action Taken
Missing values were not artificially filled. Unavailable fields were kept as NULL in the merged database.

---

## 2. Duplicate Emails

Two duplicate email records were found in the Naukri dataset.

### Action Taken
Emails were normalized and used as one of the primary matching keys. Conflicting identity information was not blindly merged.

---

## 3. Inconsistent Gig Status Values

The Gig dataset contained inconsistent status values:

- Active
- ACTIVE
- active
- Inactive
- paused
- Pune
- missing value

The value `Pune` was identified as an unexpected status value.

### Action Taken
Status values were inspected before merging and retained as source information rather than assuming that `Pune` was a valid worker status.

---

## 4. Malformed Gig Record

A Gig record contained:

`react, javascript, mysql`

in the `email_id` field.

This is clearly not a valid email address and appears to contain skill information.

### Action Taken
The malformed record was identified during validation and repaired during the cleaning process before matching.

---

## 5. Header Row Inside CBNexus Data

An extra header row was found at row 14:

`Name | Phone Number | City | Verified | Projects Completed`

### Action Taken
The repeated header row was treated as invalid data and excluded from the cleaned dataset.

---

## 6. Name Formatting Differences

Names may differ in capitalization or spacing across sources.

### Action Taken
Names were normalized by:
- removing leading/trailing spaces
- converting to lowercase
- removing repeated spaces

---

## 7. Phone Number Formatting

Phone numbers can contain country codes or non-numeric characters.

### Action Taken
Phone numbers were normalized to digits and the leading `91` was removed when a 12-digit Indian number was detected.

---

## 8. City Formatting

City names were normalized to lowercase and whitespace was cleaned.

Mappings used:
- Gurgaon → Gurugram
- Bangalore → Bengaluru
- New Delhi → Delhi

---

## 9. Cross-Source Matching

The same person can appear in multiple sources without a common ID.

### Matching priority
1. Normalized email
2. Normalized phone
3. Normalized name + city

Records with conflicting identity information were not blindly merged.

---

## 10. Unmatched Records

Some Gig and CBNexus records could not be confidently matched with an existing Naukri person.

### Action Taken
Unmatched records were retained as separate people instead of forcing an incorrect merge.

---

## 11. Final Database

SQLite was used for the merged database.

Final unique people records: **63**

Source records:
- Naukri: 42
- Gig: 32
- CBNexus: 31   