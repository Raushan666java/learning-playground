# Capstone 01 - House Price Prediction API

A complete machine learning service built with **zero third-party dependencies** (Python stdlib only): synthetic housing dataset generation, linear regression trained from scratch (gradient descent AND closed-form normal equation), feature scaling, evaluation, and a real JSON HTTP API served over `http.server`.

**Placement value**: this project mirrors exactly what interviewers probe in ML engineer rounds: how does linear regression work mathematically, when do you use gradient descent vs the normal equation, why scale features, and how do you ship a model behind an API.

---

## Requirements (feature list)

- Deterministic synthetic housing dataset generator (seeded, reproducible)
- Train/test split (80/20) with configurable seed
- Feature scaling: standardize to zero mean, unit variance
- Linear regression from scratch, two solvers:
  - Batch gradient descent (learning rate, epochs, early stopping on loss tolerance)
  - Closed-form normal equation `w = (X^T X)^-1 X^T y` solved with Gauss-Jordan elimination
- Evaluation: test RMSE printed on every run
- Minimal JSON API over `http.server` (threaded):
  - `GET /health` - liveness and model metadata
  - `GET /predict` - single house prediction, two input styles
- Unit tests (stdlib `unittest`) including a real socket-level API test

---

## Architecture

```mermaid
flowchart TD
    A["generate_housing_data(n=1000, seed=42)"] --> B["train_test_split(test_size=0.2)"]
    B --> C["standardize: zero mean, unit variance"]
    C --> D["fit_closed_form: normal equation"]
    C --> E["fit_gradient_descent: batch GD"]
    D --> F["Evaluate: RMSE on test set"]
    E --> F
    F --> G["ModelState: weights + means + stds"]
    G --> H["ThreadingHTTPServer on 127.0.0.1:8787"]
    H --> I["GET /health"]
    H --> J["GET /predict?features=1500,3,2,10,8"]
    I --> K["JSON: status, ready, samples"]
    J --> K["JSON: prediction, features"]
```

Training happens once at startup, then the model is served through the handler. The server is a `ThreadingHTTPServer`, so concurrent requests are handled in separate threads (a talking point: thread-safety of read-only model weights).

---

## Synthetic dataset

The generator is deterministic (`random.Random(seed)`) and uses a known linear formula plus Gaussian noise, so tests can verify exact recovery on the noiseless case:

| Feature | Range | Weight in true formula |
|---|---|---|
| size_sqft | 600 - 4000 (uniform) | +250 per sqft |
| bedrooms | 1 - 5 (int) | +15000 per bedroom |
| bathrooms | 1 - 4 (int) | +12000 per bathroom |
| age_years | 0 - 60 (int) | -800 per year |
| location_score | 0 - 10 (uniform) | +25000 per point |

```
price = 50000 + 250*size + 15000*bedrooms + 12000*bathrooms - 800*age + 25000*location + N(0, 20000)
```

---

## API endpoints

| Method | Path | Query parameters | Success response | Error response |
|---|---|---|---|---|
| GET | `/health` | none | `200` `{"status": "ok", "model": "linear-regression", "ready": true, "samples": 1000, "features": ["size_sqft", ...]}` | `503` if no model loaded |
| GET | `/predict` | `features=1500,3,2,10,8` (comma-separated, 5 values) OR named params `size_sqft=1500&bedrooms=3&bathrooms=2&age_years=10&location_score=8` | `200` `{"status": "ok", "prediction": 324561.78, "features": {"size_sqft": 1500.0, ...}}` | `400` malformed/wrong count, `404` unknown route |

---

## Project structure

```
01-house-price-prediction/
├── README.md
├── code/
│   └── linear-regression-api.py
└── tests/
    └── test_linear_regression.py
```

---

## How to run

Requirements: Python 3.9+ only. No `pip install` needed, nothing to download.

```bash
# Train, evaluate, print RMSE, and exit (no server)
python code/linear-regression-api.py --no-serve

# Train and serve the API on 127.0.0.1:8787
python code/linear-regression-api.py

# Custom port / hyperparameters
python code/linear-regression-api.py --port 9000 --n 2000 --epochs 3000 --learning-rate 0.05
```

Test the API (second terminal):

```bash
curl "http://127.0.0.1:8787/health"
curl "http://127.0.0.1:8787/predict?features=1500,3,2,10,8"
curl "http://127.0.0.1:8787/predict?size_sqft=1500&bedrooms=3&bathrooms=2&age_years=10&location_score=8"
```

PowerShell equivalent: `Invoke-RestMethod "http://127.0.0.1:8787/predict?features=1500,3,2,10,8"`

Expected output (training run):

```
Dataset: 1000 samples, 5 features, seed=42
Train samples: 800 | Test samples: 200
Closed form  RMSE: 20043.12
Gradient     RMSE: 20043.13
```

RMSE lands close to the injected noise standard deviation (20000), which is exactly what a correct linear model should achieve: it can explain the signal, not the noise.

---

## How to test

```bash
# From the project root
python -m unittest discover -s tests -v

# Or from inside the tests folder
python -m unittest discover -v
```

The suite covers: dataset shape and determinism, split ratio, standardization statistics, GD loss monotonic decrease, GD convergence to the closed-form solution, exact recovery on noiseless data, prediction shapes, and the full HTTP layer (real socket, `/health`, `/predict`, 400 and 404 paths).

---

## Deployment notes (Docker)

The service is a single stdlib script, so the image is tiny and dependency-free.

`Dockerfile`:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY code/linear-regression-api.py /app/
EXPOSE 8787
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8787/health')"
CMD ["python", "linear-regression-api.py", "--host", "0.0.0.0", "--port", "8787"]
```

```bash
docker build -t house-price-api .
docker run -p 8787:8787 house-price-api
```

`docker-compose.yml`:

```yaml
services:
  api:
    build: .
    ports:
      - "8787:8787"
    environment:
      PYTHONUNBUFFERED: "1"
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8787/health')"]
      interval: 30s
      timeout: 3s
      retries: 3
```

Production notes:
- Bind `0.0.0.0` inside the container so the port mapping works (default is loopback-only, which is correct for local dev)
- Scale out behind a load balancer: the model is read-only after startup, so replicas are stateless and interchangeable
- For real traffic move to FastAPI/uvicorn or a model server; the stdlib server is for teaching and interviews
- Retrain as new data arrives; version the weights, not just the code

---

## Interview talking points

**Machine learning**
- Normal equation vs gradient descent: closed form is exact but costs `O(d^3)` for the matrix inverse and needs `X^T X` invertible; gradient descent scales to millions of rows and high dimensions, and is the foundation of deep learning. Mention when you would choose each.
- Feature scaling: standardization makes GD converge faster because the loss surface becomes rounder (Hessian condition number drops). Tree models do not need it, linear models and anything gradient-based do.
- RMSE interpretation: on this synthetic data the irreducible error is the injected noise (std 20000), so a test RMSE near 20000 proves the model recovered the true signal without overfitting.
- Gauss-Jordan elimination as a from-scratch linear solver; `w = (X^T X)^-1 X^T y` derived from minimizing `||Xw - y||^2`.

**MLOps / serving**
- Why a `ThreadingHTTPServer`: concurrent request handling with a read-only model is thread-safe; scaling up means more replicas, not locks.
- Health vs prediction endpoints: health checks feed orchestrators (Docker healthcheck, k8s liveness/readiness probes).
- Input validation at the API boundary (400 on malformed features) is the difference between a demo and a service.
- In production you would add request logging, rate limiting, request ID correlation, and model versioning.

**Why this matters in interviews**
This project is the exact skeleton of an ML engineer take-home: data -> model -> metric -> API. In interviews you can walk through the whole pipeline from memory, derive the normal equation on a whiteboard, explain why scaling matters with a condition-number argument, and describe how you would containerize and monitor the service. That combination (math + code + ops) is what separates ML engineers from script users.

---

## Extension ideas

- Add a second model (ridge with L2 penalty) and compare RMSE
- Add `/predict/batch` accepting a JSON array
- Persist weights as JSON and load them on startup (model versioning)
- Add request logging middleware to the handler
- Train on the Boston housing-style real dataset (no external deps: write a CSV parser)
