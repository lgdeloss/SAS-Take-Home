## 🧠 Model Registry API

A minimal REST API built with **FastAPI** to manage machine learning models in a registry.

### ✨ Features

* Register a new ML model (`POST /models`)
* List all registered models (`GET /models`)
* Retrieve model details by ID (`GET /models/{id}`)

Each model includes:

* `id` (UUID)
* `name` (string)
* `version` (string)
* `created_at` (timestamp)

---

## 🚀 Getting Started

### 🔧 Prerequisites

* Python 3.8+
* (Optional) Docker installed

---

## ⚙️ Running Locally

1. **Install dependencies:**

   ```bash
   pip install fastapi uvicorn
   ```

2. **Start the server:**

   ```bash
   uvicorn main:app --reload
   ```

---

## 🐳 Running with Docker

1. **Build the image:**

   ```bash
   docker build -t model-registry-api .
   ```

2. **Run the container:**

   ```bash
   docker run -p 8000:8000 model-registry-api
   ```

---

## 🧪 Example Usage

**Register a model:**

```bash
curl -X POST http://localhost:8000/models \
  -H "Content-Type: application/json" \
  -d '{"name": "my_model-1", "version": "1.0.0"}'
```

```bash
curl -X GET 'http://127.0.0.1:8000/models'
```

```bash
curl -X GET 'http://127.0.0.1:8000/models/<id>'
```

---

##  Earthly CI
The CI/CD for this project uses earthly.dev, so you'll need that and docker installed.

If you'd like to test the CI in one go:


```bash
earthly +ci
```

Or the individual steps one at a time:
```bash
# for unit test
earthly +test

# for lint test
earthly +lint

# for format check
earthly +format-check
```