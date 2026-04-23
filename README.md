# Profile Enrichment & Query API

This project is a FastAPI-based backend service that enriches user profiles using external APIs and provides a powerful query interface for filtering, sorting, pagination, and natural language search.

It is designed as a lightweight demographic intelligence system, enabling clients (e.g., marketing or analytics teams) to quickly extract insights from structured profile data.

---

## 🚀 Features

* Multi-API data enrichment (gender, age, nationality)
* Persistent storage using SQLAlchemy
* Idempotent profile creation (no duplicates)
* Advanced filtering (multiple conditions)
* Sorting (by age, gender_probability, timestamp)
* Pagination (page + limit)
* Natural language search (rule-based parsing)
* Structured error handling
* CORS enabled for external access

---

## 🧰 Tech Stack

* **FastAPI** – API framework
* **SQLAlchemy** – ORM
* **SQLite** (default) – database (can be replaced with PostgreSQL)
* **Pydantic** – validation and serialization
* **httpx** – async external API calls

---

## 📡 External APIs Used

* Genderize → https://api.genderize.io
* Agify → https://api.agify.io
* Nationalize → https://api.nationalize.io

These APIs require no authentication.

---

## 📦 Project Structure

```
app/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── services/
│   ├── exceptions.py
│   ├── crud_profile_service.py
│   ├── filter_services.py
│   ├── services.py
│   └── nlp_services.py
    └── mappings.py
└── routes.py
└── README.md
└── seed.py
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash 
git clone https://github.com/thegirlSynth/hng14-backend-stage2-profile-enrichment-query-api
cd hng14-backend-stage2-profile-enrichment-query-api
```

---

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate     # Linux/macOS
venv\Scripts\activate        # Windows
```

---

### 3. Install dependencies

```bash 
pip install -r requirements.txt
```

---

### 4. Run the server

```
uvicorn app.main:app --reload
```

---

### 5. Access API

```
http://127.0.0.1:8000
```

Interactive docs:

```
http://127.0.0.1:8000/docs
```

---

## 🌱 Data Seeding

Seed the database with the provided dataset (2026 profiles).

### Key behavior:

* No duplicate records are created
* Existing profiles are skipped (idempotent seeding)

### Example:

```bash
python seed.py
```

---

## 📬 API Endpoints

---

### 1. Create Profile

**POST** `/api/profiles`

Request:

```json
{
  "name": "ella"
}
```

* Calls external APIs
* Applies classification logic
* Stores result

If profile already exists:

```json
{
  "status": "success",
  "message": "Profile already exists",
  "data": { ... }
}
```

---

### 2. Get All Profiles

**GET** `/api/profiles`

Supports:

#### 🔍 Filtering

* gender
* age_group
* country_id
* min_age
* max_age
* min_gender_probability
* min_country_probability

#### 📊 Sorting

* sort_by → age | created_at | gender_probability
* order → asc | desc

#### 📄 Pagination

* page (default: 1)
* limit (default: 10, max: 50)

Example:

```
/api/profiles?gender=male&country_id=NG&min_age=25&sort_by=age&order=desc&page=1&limit=10
```

---

### 3. Natural Language Search

**GET** `/api/profiles/search?q=...`

Example:

```
/api/profiles/search?q=young males from nigeria
```

Supports pagination as well.

---

### 4. Get Single Profile

**GET** `/api/profiles/{id}`

---

### 5. Delete Profile

**DELETE** `/api/profiles/{id}`

Returns `204 No Content`.

---

## 🧠 Natural Language Query Parsing

### Overview

The `/api/profiles/search` endpoint allows querying using plain English.

The system uses a **rule-based parser** that converts natural language into structured filters.

---

### 🧩 Parsing Strategy

1. Normalize input (lowercase)
2. Tokenize query into words
3. Match keywords against predefined maps
4. Convert matches into filters
5. Pass filters into query engine

Example:

```
"young males from nigeria"
↓
{
  "gender": "male",
  "min_age": 16,
  "max_age": 24,
  "country_id": "NG"
}
```

---

### 🔑 Supported Keywords

#### Gender

* male, males → gender=male
* female, females → gender=female
* guy, guys -> gender=male
* males and females → gender=[male, female]

---

#### Age Groups

* child → age_group=child
* teenager → age_group=teenager
* adult → age_group=adult
* senior → age_group=senior

---

#### Age Modifiers

* young → age 16–24
* above X → age > X
* below X → age < X
* above X and below Y → X < age < Y

---

#### Country Mapping

* nigeria → NG
* kenya → KE
* angola → AO
* usa → US
* uk → GB


**Also supports multiple country queries**
  - nigeria and france → NG, FR

**And limited typo handling using fuzzy search**
  - nigeria and anngollla → NG, AO
---

### ❌ Limitations

* No negation support ("not from nigeria")
* No synonym expansion beyond predefined keywords
* No complex sentence understanding

---

### ⚠️ Edge Cases

If query cannot be interpreted:

```json
{
  "status": "error",
  "message": "Unable to interpret query"
}
```

---

## ⚠️ Error Handling

All errors follow:

```json
{
  "status": "error",
  "message": "..."
}
```

---

## 📊 Data Model

| Field               | Type             |
| ------------------- | ---------------- |
| id                  | UUID v7          |
| name                | VARCHAR (unique) |
| gender              | VARCHAR          |
| gender_probability  | FLOAT            |
| age                 | INT              |
| age_group           | VARCHAR          |
| country_id          | VARCHAR(2)       |
| country_name        | VARCHAR          |
| country_probability | FLOAT            |
| created_at          | TIMESTAMP        |

---

## ⚡ Performance Considerations

* Indexed frequently queried fields (gender, age, country_id)
* Filters applied at database level (no in-memory filtering)
* Pagination prevents large result sets
* Query engine avoids unnecessary full-table scans

---

## 🌍 CORS

Enabled for all origins:

```
Access-Control-Allow-Origin: *
```

---

## 📝 Notes

* All timestamps are in **UTC ISO 8601**
* All IDs use **UUID v7**
* Filtering is case-insensitive
* All filters are combinable

---

## 🔮 Future Improvements

* Redis caching for faster repeated queries
* PostgreSQL + indexing optimizations
* Fuzzy search for natural language queries
* Synonym support in parser
* Rate limiting for API calls
* Full-text search integration

---

