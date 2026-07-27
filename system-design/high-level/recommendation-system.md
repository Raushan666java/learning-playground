# Recommendation System — High-Level Design

## Requirements

### Functional
- Generate personalized recommendations (items, content, products)
- Support multiple surfaces: homepage, product page, email, search
- Real-time (user session) and batch (offline) recommendations
- Multiple strategies: collaborative filtering, content-based, popular
- A/B testing for model comparison
- User feedback loop (clicks, purchases, skips)
- Cold start handling for new users and new items

### Non-Functional
- **Latency**: < 100ms p99 for online inference
- **Throughput**: 50K QPS peak
- **Freshness**: Model updates within 1 hour for online features
- **Accuracy**: AUC > 0.75, Precision@10 > 0.4
- **Scalability**: 100M users, 10M items

## Architecture

```mermaid
graph TB
    subgraph Data Sources
        A[User Events]
        B[Item Catalog]
        C[User Profile]
    end

    subgraph Data Pipeline
        D[Kafka]
        E[Spark Streaming]
        F[Airflow DAG]
        G[(Data Lake - S3)]
    end

    subgraph Feature Store
        H[Redis Feature Cache]
        I[(PostgreSQL - Feature Registry)]
        J[Feature Computation]
    end

    subgraph Model Serving
        K[Model Registry (MLflow)]
        L[Inference Service]
        M[Ensemble Ranker]
    end

    subgraph Online
        N[API Gateway]
        O[Recommendation Service]
        P[Redis - Cached Results]
    end

    subgraph Clients
        Q[Web]
        R[Mobile]
        S[Email]
    end

    A --> D
    B --> F
    C --> F
    D --> E --> G
    F --> G
    G --> J --> H
    J --> I
    H --> L
    L --> M
    K --> L
    Q --> N --> O
    R --> N
    M --> O
    O <--> P
    S --> O
```

## Components

### Data Pipeline
- **Kafka** ingests real-time events: page views, clicks, purchases, ratings
- **Spark Streaming** aggregates user features every 5 min: last N clicks, category affinity, session duration
- **Airflow** runs nightly batch jobs: collaborative filtering (ALS), item embeddings, popularity scores
- **Data Lake (S3/Parquet)** stores historical events partitioned by date

### Feature Store
- **Online features** in Redis (low-latency): user embedding, recent clicks, real-time affinity
- **Offline features** in PostgreSQL: user demographics, item metadata, aggregated stats
- **Feature Registry** tracks feature names, types, sources, freshness guarantees

### Model Serving
- **Model Registry** (MLflow): versioned models with staging/production tags
- **Inference Service**: gRPC endpoints for model prediction
  - Collaborative Filtering: matrix factorization embeddings, dot product similarity
  - Content-Based: TF-IDF + cosine similarity on item descriptions
  - Popularity: trending items decayed by 24h half-life
- **Ensemble Ranker**: weighted combination, LTR (LambdaMART) re-ranks top 500 candidates

### Recommendation Service
- `GET /v1/recommend?user_id=X&surface=homepage&limit=10`
  - If user in Redis cache → return cached (TTL: 5 min)
  - Else → call inference pipeline → ensemble → filter (already purchased, blocked) → rank → return
- Logs impressions + clicks for feedback loop

## Cold Start Strategies

| Scenario | Approach |
|----------|----------|
| **New user** | Fallback to popularity + location-based + onboarding survey preferences. Warm up cache after 10 interactions |
| **New item** | Content-based using metadata (category, tags, description). Boost for 48h exploration period |
| **New session** | Real-time: last N clicks within session. If < 3 → popularity. Else → session-based CF using item co-occurrence |
| **Sparse data** | Hybrid: fill CF gaps with content-based scores. Matrix factorization + side information (lightFM) |

## Real-time vs Batch

| Aspect | Real-time | Batch |
|--------|-----------|-------|
| **Trigger** | User event (click, page load) | Nightly cron / Airflow |
| **Latency** | < 100ms | 2–6 hours |
| **Compute** | Lightweight (Redis lookup, dot product) | Heavy (ALS, embedding training) |
| **Model** | Pre-computed embeddings + cache | Full model training |
| **Examples** | "Users who viewed X also viewed", session-based | "Recommended for you", email digests |
| **Storage** | Redis, in-memory | S3, PostgreSQL |

## A/B Testing Pipeline

```mermaid
graph LR
    A[User] --> B[Traffic Splitter]
    B --> C[Control: Popularity]
    B --> D[Variant A: CF]
    B --> E[Variant B: Hybrid]
    C & D & E --> F[Event Logger]
    F --> G[Stats Engine]
    G --> H[Dashboard]
```

- Split by user_id hash modulo 100
- Metrics: CTR, conversion rate, revenue per user, diversity (% unique categories)
- Minimum 7-day run, significance at p < 0.05
- Winning model promoted to 100% via Feature Store flag

## Trade-offs

- **Accuracy vs Diversity**: Pure CF creates filter bubbles. Add diversity penalty (MMR: Max Marginal Relevance) in ranker
- **Freshness vs Cost**: Streaming pipeline costs 3x batch. Use batch for most users, streaming for active sessions
- **Personalization vs Privacy**: User embeddings can leak preferences. Differential privacy on logs, opt-out mechanism
- **Scale vs Latency**: ANN (HNSW) for candidate retrieval instead of brute-force. 500 candidates → top 10 via ranking model
