# Patient Management API — Learn FastAPI 2026

A hands-on CRUD REST API where I practiced FastAPI routing, Pydantic v2 validation, query/path parameters, and JSON file persistence using a patient records domain.

<p align="center">
  <img src="https://img.shields.io/badge/level-foundation-orange" alt="Level: Foundation" />
  <img src="https://img.shields.io/badge/Python-3.12-blue" alt="Python 3.12" />
  <img src="https://img.shields.io/badge/FastAPI-0.168.3-009688" alt="FastAPI 0.168.3" />
  <img src="https://img.shields.io/badge/Pydantic-2.14.4-E92063" alt="Pydantic 2.14.4" />
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License" />
</p>

<table>
  <thead>
    <tr>
      <th colspan="2">Link Matrix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>GitHub</td>
      <td><a href="https://github.com/Sonu0Sharma/Patient_Management_API--Learn_FastAPI_2026">https://github.com/Sonu0Sharma/Patient_Management_API--Learn_FastAPI_2026</a></td>
    </tr>
    <tr>
      <td>Prerequisite Repo (Pydantic)</td>
      <td><a href="https://github.com/Sonu0Sharma/Learn_Pydantic_2026">https://github.com/Sonu0Sharma/Learn_Pydantic_2026</a></td>
    </tr>
    <tr>
      <td>Blog (REST APIs)</td>
      <td><a href="https://medium.com/@sonusharmaofficial01mail/rest-apis-explained-core-principles-http-methods-status-codes-and-design-best-practices-api-9ef352dc369e">https://medium.com/@sonusharmaofficial01mail/rest-apis-explained-core-principles-http-methods-status-codes-and-design-best-practices-api-9ef352dc369e</a></td>
    </tr>
    <tr>
      <td>Blog (FastAPI Fundamentals)</td>
      <td><a href="https://medium.com/@sonusharmaofficial01mail/fastapi-fundamentals-routing-parameters-validation-responses-and-error-handling-part-2-1afdd3c71409">https://medium.com/@sonusharmaofficial01mail/fastapi-fundamentals-routing-parameters-validation-responses-and-error-handling-part-2-1afdd3c71409</a></td>
    </tr>
    <tr>
      <td>Blog (Patient Management API)</td>
      <td><a href="https://medium.com/@sonusharmaofficial01mail/patient-management-api-building-with-fastapi-and-pydantic-project-walkthrough-1719684fb186">https://medium.com/@sonusharmaofficial01mail/patient-management-api-building-with-fastapi-and-pydantic-project-walkthrough-1719684fb186</a></td>
    </tr>
  </tbody>
</table>

<p align="center">
  <img src="./assets/swagger-ui-docs.png" alt="Swagger UI (/docs) showing all eight Patient Management API endpoints" width="90%" />
</p>

> **Context:** This repository documents my hands-on exploration of FastAPI fundamentals with Pydantic v2. The focus is on building working familiarity with REST API patterns through practice — the code here reflects a learning exercise, not a finished production service.

---

## What This Covers

- **Basic Routing & Responses**: Health/info endpoints (`GET /`, `GET /about`) returning structured JSON with explicit `JSONResponse` status codes.
- **Path & Query Parameters**: Dictionary lookup by patient ID (`GET /view/{id}` with `Path` metadata) and dynamic sorting (`GET /sort?sort_by=&order=` with `Query` validation).
- **Schema Validation (`Patient`)**: Enforcing field types, numeric constraints (`gt`, `lt`), allowed enum values (`Literal`), and derived `@computed_field` properties (`bmi` and `verdict`).
- **Create & Duplicate Handling**: Validating incoming payloads on `POST /create`, rejecting existing IDs with HTTP `400`, excluding `id` from the stored nested object, and returning HTTP `201`.
- **Partial Updates (`PatientUpdate`)**: Handling `PUT /edit/{patient_id}` with `Optional` fields, `model_dump(exclude_unset=True)`, merging into the existing record, and re-instantiating `Patient` so `bmi` and `verdict` recalculate automatically.
- **Deletion & Error Handling**: Removing records on `DELETE /delete/{patient_id}` and using `HTTPException` (`400`, `404`) for invalid requests and missing records.
- **JSON Persistence**: Reading and saving nested patient dictionaries in `patients.json` via `load_data()` and `save_data()` with readable indentation (`indent=2`).

![Seven-step partial update flow showing exclude_unset=True and Patient re-validation](./assets/patient-api-update-flow.png)

### Endpoints

- `GET /` — API status and greeting
- `GET /about` — Short API description
- `GET /view` — Return all stored patient records
- `GET /view/{id}` — Return a single patient record (`[id, record]`) or `404`
- `GET /sort` — Sort patients by `height`, `weight`, or `bmi` (`asc` or `desc`)
- `POST /create` — Validate and add a new patient record (`201` / `400`)
- `PUT /edit/{patient_id}` — Partially update a patient and recompute derived fields (`200` / `404`)
- `DELETE /delete/{patient_id}` — Remove a patient and return the deleted record (`200` / `404`)

![ReDoc interactive API reference showing all eight endpoints](./assets/redoc-docs.png)

---

## Repository Structure

```text
.
├── assets/                  # Swagger UI, ReDoc, and update-flow visuals
├── main.py                  # FastAPI app, JSON helpers, and CRUD endpoints
├── models.py                # Pydantic Patient and PatientUpdate models
├── patients.json            # Local JSON storage (6 sample records, P001–P006)
├── json_data_creation.txt   # Study note on nested dicts and json.dump()
├── .python-version          # Pinned Python 3.12 version
├── pyproject.toml           # Package metadata and dependencies
├── uv.lock                  # Locked dependency graph
├── .gitignore               # Ignores .venv/, caches, .env, and .DS_Store
├── LICENSE                  # MIT License
└── README.md
```

Note: `.venv/` and `__pycache__/` are created locally and are gitignored.

## Technologies

- **Language:** Python `3.12` (`3.12.4`)
- **Framework:** `FastAPI` `0.168.3`
- **Validation:** `Pydantic` `2.14.4`
- **Server:** `Uvicorn` `0.58.0`
- **Tooling:** `uv` `0.13.9` for virtual environment and dependency management

## Getting Started

```bash
git clone https://github.com/Sonu0Sharma/Patient_Management_API--Learn_FastAPI_2026.git
cd Patient_Management_API--Learn_FastAPI_2026
uv sync
uv run uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` in your browser to explore and test every endpoint through FastAPI's interactive Swagger UI.

## Reflections

Practicing all four CRUD operations over a local JSON file made the boundary between FastAPI routing and Pydantic validation much clearer — especially how `PatientUpdate` with `exclude_unset=True` preserves untouched fields while re-validating through `Patient` keeps `bmi` and `verdict` accurate. Working through lookups, sorting, and error codes also highlighted why hash-table lookups (`if id in data`) and consistent schemas (`examples=[...]` and `exclude={'id'}`) matter even in small APIs. Next, I plan to replace flat-file JSON storage with a proper database and explore authentication and automated tests.

## License

This repository is licensed under the [MIT License](./LICENSE).
