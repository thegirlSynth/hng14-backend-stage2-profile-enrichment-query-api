# Data Persistence and API Design

This project is a FastAPI-based service that takes a user’s name, enriches it using multiple external data sources, applies some classification logic, and stores the result for later retrieval.

The goal is to demonstrate API design, multi-service integration, data validation, and persistence in a clean and maintainable way.

---

## 🚀 What It Does

Given a name, the API:

1. Calls three external services:

   * Gender prediction
   * Age estimation
   * Nationality prediction

2. Applies business logic:

   * Classifies the age into a group (child, teenager, adult, senior)
   * Selects the most probable nationality

3. Stores the result in a database

4. Exposes endpoints to:

   * Create profiles
   * Retrieve profiles
   * Filter profiles
   * Delete profiles

---

## 🧰 Tech Stack

* **FastAPI** – API framework
* **SQLAlchemy** – ORM for database interaction
* **SQLite** (default) – lightweight database (can be swapped for PostgreSQL)
* **Pydantic** – data validation and serialization
* **httpx** – async HTTP client for external API calls

---

## 📡 External APIs Used

* Genderize → `https://api.genderize.io`
* Agify → `https://api.agify.io`
* Nationalize → `https://api.nationalize.io`

No API keys are required.

---

## 📦 Project Structure

```
app/
├── main.py
├── core/
├── models/
├── schemas/
├── services/
├── crud/
└── api/routes/
```

The structure separates concerns clearly:

* **services** handle external calls and logic
* **crud** handles database operations
* **routes** define endpoints

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd <project-folder>
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

---

## 📬 API Endpoints

### 1. Create Profile

**POST** `/api/profiles`

Request body:

```json
{
  "name": "ella"
}
```

* If the profile already exists, it returns the existing record.
* Otherwise, it fetches data, processes it, and stores it.

---

### 2. Get Single Profile

**GET** `/api/profiles/{id}`

Returns a full profile by ID.

---

### 3. Get All Profiles

**GET** `/api/profiles`

Optional query parameters:

* `gender`
* `country_id`
* `age_group`

Example:

```
/api/profiles?gender=male&country_id=NG
```

Filtering is case-insensitive.

---

### 4. Delete Profile

**DELETE** `/api/profiles/{id}`

Returns `204 No Content` on success.

---

## ⚠️ Error Handling

All errors follow a consistent format:

```json
{
  "status": "error",
  "message": "Something went wrong"
}
```

Common cases:

* **400** – Missing or empty name
* **422** – Invalid request payload
* **404** – Profile not found
* **502** – External API returned invalid data
* **500** – Internal server error

---

## 🧠 Business Logic

### Age Classification

* 0–12 → child
* 13–19 → teenager
* 20–59 → adult
* 60+ → senior

### Nationality Selection

The country with the highest probability from the Nationalize response is selected.

---

## 🔁 Idempotency

The API ensures that the same name is not stored multiple times.

If a profile already exists:

```json
{
  "status": "success",
  "message": "Profile already exists",
  "data": { ... }
}
```

---

## 🌍 CORS

CORS is enabled for all origins:

```
Access-Control-Allow-Origin: *
```

This ensures compatibility with external clients and automated graders.

---

## 🧪 Testing the API

You can test using:

* FastAPI docs → `http://127.0.0.1:8000/docs`
* Postman
* curl

Example:

```bash
curl -X POST http://127.0.0.1:8000/api/profiles \
  -H "Content-Type: application/json" \
  -d '{"name": "ella"}'
```

---

## 📝 Notes

* All timestamps are returned in **UTC (ISO 8601)** format.
* IDs are generated using **UUID v7**.
* The system avoids storing incomplete or invalid external data.
