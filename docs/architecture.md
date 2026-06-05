# 🏗️ Architecture

## System Flow
User Data → Data Store → Recommendation Engine → Ranking → API → UI

---

## Components

### Data Layer
- Products & Users
- Stored using HashMaps

### DataStore
- O(1) lookup
- Category indexing

### Recommendation Engine
- Similarity scoring
- Ranking (Sorting)
- Top-N (Heap)

### ML Layer
- User-item matrix
- Cosine similarity

### API Layer
- Flask endpoints
- JSON responses

### UI Layer
- HTML + CSS + JS
- Dynamic API calls

---

## Complexity

- Lookup → O(1)
- Heap → O(n log k)
- Sorting → O(n log n)