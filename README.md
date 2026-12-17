# DisasterFlow AI

Spatiotemporal AI system for predictive disaster risk mapping and dynamic emergency resource allocation.

---

## Architecture Overview

DisasterFlow AI consists of:
1. **Backend API (`FastAPI`)**: Runs on port `8010`.
   - Incorporates spatial graph nodes and Spatio-Temporal Graph Neural Network (ST-GNN) predictions.
   - Computes flood probability, emergency priority scores, and resource allocation deficits.
   - Endpoints include:
     - `GET /health`: Health check and ST-GNN coverage status.
     - `GET /prediction`: High-level overview of total nodes, flood risk distribution, resource deficit, and forecast stats.
     - `GET /priorities`: Node-level disaster risk and resource allocation ranking.
     - `GET /emergency-top10`: Top 10 critical locations requiring immediate emergency response.
     - `GET /resources`: Resource allocation breakdown and shortages.
     - `GET /risk-thresholds`: Dynamic risk classification thresholds.
     - `GET /stgnn-status`: ST-GNN model inference telemetry and dataset stats.
     - `GET /node-status`: Node mapping verification status.

2. **Frontend UI (`React 19 + Vite + Leaflet`)**: Runs on port `5173`.
   - Interactive GIS map powered by Leaflet and OpenStreetMap.
   - Real-time flood risk markers colored by risk severity (CRITICAL, HIGH, MEDIUM, LOW).
   - Priority rankings, resource allocation monitor, emergency actions, and ST-GNN forecast telemetry.

---

## Quick Start

### 1. Run Everything (Unified Runner)

Simply run:
```bash
python run_project.py
```
Or double-click `start.bat` on Windows.

Once running:
- **Web Dashboard**: [http://127.0.0.1:5173/](http://127.0.0.1:5173/)
- **Backend API**: [http://127.0.0.1:8010/](http://127.0.0.1:8010/)
- **Interactive Swagger Docs**: [http://127.0.0.1:8010/docs](http://127.0.0.1:8010/docs)

---

### 2. Run Manually

**Start Backend:**
```bash
cd backend
python main.py
```
*(Or `uvicorn main:app --host 127.0.0.1 --port 8010`)*

**Start Frontend:**
```bash
cd frontend
npm run dev
```
