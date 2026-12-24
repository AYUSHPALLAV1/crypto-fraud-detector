# 🔐 PS11 Crypto Fraud Detector

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)
![Vite](https://img.shields.io/badge/Vite-8-646CFF?logo=vite&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/TailwindCSS-4-06B6D4?logo=tailwindcss&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

**An AI-powered Bitcoin transaction fraud detection system using ensemble ML models trained on the Elliptic Dataset.**

</div>

---

## 🌐 Live Demo

| Service | URL |
|---|---|
| Frontend | [crypto-fraud-detector.vercel.app](https://crypto-fraud-detector.vercel.app) |
| Backend API | [crypto-fraud-detector-api.onrender.com](https://crypto-fraud-detector-api.onrender.com) |
| API Docs | [/docs](https://crypto-fraud-detector-api.onrender.com/docs) |

> **Note**: The Render free tier sleeps after 15 minutes of inactivity. First request may take ~30 seconds.

---

## ✨ Features

- 🔮 **ML Predictions** — Ensemble of Random Forest + XGBoost trained on the Elliptic Bitcoin dataset
- 🗺️ **Transaction Graph Explorer** — Cytoscape.js-powered interactive graph of BTC transaction flows
- 🔍 **Address Tracer** — Real-time Bitcoin address risk analysis using live blockchain APIs
- 📊 **Dashboard** — Statistics, model performance metrics, and timeline visualization
- 📋 **Cluster Reports** — Address clustering and suspicious pattern detection
- 🧠 **SHAP Explainability** — Understand why a transaction was flagged as illicit

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────┐
│                   User Browser                       │
└──────────────────────┬──────────────────────────────┘
                       │
              ┌────────▼────────┐
              │   Vercel CDN    │   React + Vite (static)
              │  (Frontend)     │   TailwindCSS, Recharts,
              └────────┬────────┘   Cytoscape.js
                       │ REST API
              ┌────────▼────────┐
              │  Render.com     │   FastAPI (Python)
              │  (Backend)      │   RF + XGBoost ML Models
              └────────┬────────┘   SQLite DB
                       │
          ┌────────────┼────────────┐
          │            │            │
   Blockchain.info  Bitcoin     Elliptic
   Live API       Abuse API    Dataset
```

---

## 🛠️ Tech Stack

### Frontend
| Technology | Version | Purpose |
|---|---|---|
| React | 19 | UI Framework |
| Vite | 8 | Build Tool |
| TailwindCSS | 4 | Styling |
| React Router | 7 | Navigation |
| Recharts | 3 | Data Visualization |
| Cytoscape.js | 3 | Graph Visualization |
| Framer Motion | 12 | Animations |
| Zustand | 5 | State Management |
| TanStack Query | 5 | Data Fetching |

### Backend
| Technology | Version | Purpose |
|---|---|---|
| FastAPI | 0.115 | REST API |
| Uvicorn | — | ASGI Server |
| scikit-learn | — | Random Forest |
| XGBoost | — | Gradient Boosting |
| SHAP | — | Model Explainability |
| Pandas | — | Data Processing |
| NumPy | — | Numerical Operations |
| SQLite | — | Trace History DB |
| python-dotenv | — | Environment Variables |

---

## 🚀 Local Development Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- Git

### 1. Clone the repository
```bash
git clone https://github.com/AYUSHPALLAV1/crypto-fraud-detector.git
cd crypto-fraud-detector
```

### 2. Backend Setup
```bash
cd backend

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\activate      # Windows
source venv/bin/activate      # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env and add your BITCOIN_ABUSE_KEY

# Start the backend server
uvicorn main:app --reload --port 8000
```

> API will be available at `http://localhost:8000`  
> Swagger docs at `http://localhost:8000/docs`

### 3. Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Create environment file for local dev
echo "VITE_API_BASE_URL=http://localhost:8000/api" > .env.local

# Start development server
npm run dev
```

> Frontend will be available at `http://localhost:5173`

---

## 📁 Project Structure

```
crypto-fraud-detector/
├── backend/
│   ├── main.py              # FastAPI app entry point
│   ├── requirements.txt     # Python dependencies
│   ├── .env.example         # Environment variable template
│   ├── data/
│   │   ├── elliptic_txs_classes.csv    # Transaction labels
│   │   ├── elliptic_txs_edgelist.csv   # Transaction graph edges
│   │   ├── feature_importances.csv     # Pre-computed feature importance
│   │   └── test_top80.csv              # Pre-processed test data (top 80 features)
│   ├── models/
│   │   ├── rf_model.pkl        # Trained Random Forest (~7.7 MB)
│   │   ├── xgb_model.pkl       # Trained XGBoost (~860 KB)
│   │   ├── scaler.pkl          # Feature scaler
│   │   └── feature_medians.npy # Feature median values
│   ├── modules/
│   │   ├── model_service.py    # ML inference + SHAP
│   │   ├── dataset_loader.py   # CSV loading
│   │   ├── graph_builder.py    # Transaction graph construction
│   │   ├── blockchain_api.py   # Live blockchain.info API
│   │   ├── bitcoin_abuse_api.py # Bitcoin Abuse Database API
│   │   └── feature_extractor.py
│   ├── routers/
│   │   ├── predict_routes.py  # /api/predict/*
│   │   ├── trace_routes.py    # /api/trace/*
│   │   ├── graph_routes.py    # /api/graph/*
│   │   ├── dataset_routes.py  # /api/dataset/*
│   │   └── report_routes.py   # /api/report/*
│   └── database/
│       ├── db.py              # SQLite connection
│       └── models.py          # Table definitions
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx            # Root component + routing
│   │   ├── api.js             # Axios API client
│   │   ├── store.js           # Zustand state store
│   │   ├── pages/
│   │   │   ├── Home.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── AddressTracer.jsx
│   │   │   ├── GraphExplorer.jsx
│   │   │   ├── MLPredictions.jsx
│   │   │   └── ClusterReport.jsx
│   │   └── components/
│   │       ├── Navbar.jsx
│   │       ├── RiskBadge.jsx
│   │       └── StatCard.jsx
│   ├── vercel.json            # Vercel SPA routing config
│   ├── vite.config.js
│   └── package.json
│
├── render.yaml                # Render deployment config
└── README.md
```

---

## 🌍 Deployment

### Backend → Render.com

1. Go to [render.com](https://render.com) → **New Web Service**
2. Connect your GitHub repo
3. Set settings:
   - **Root Directory**: `backend`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
4. Add Environment Variables:
   - `BITCOIN_ABUSE_KEY` = your key
5. Click **Deploy**

### Frontend → Vercel

1. Go to [vercel.com](https://vercel.com) → **New Project**
2. Import your GitHub repo
3. Set settings:
   - **Root Directory**: `frontend`
   - **Framework Preset**: Vite
4. Add Environment Variables:
   - `VITE_API_BASE_URL` = `https://your-render-backend.onrender.com/api`
5. Click **Deploy**

---

## 📊 ML Model Details

The system uses an **ensemble** of two models trained on the [Elliptic Bitcoin Dataset](https://www.kaggle.com/datasets/ellipticco/elliptic-data-set):

Run `python audit_split.py` with local top-80 CSV exports. A local snapshot contained 29,894 training rows and 16,670 test rows, with 1,083 test rows labeled 1. No transaction IDs overlapped. The test IDs and labels were unchanged in the local test_smote export.

This check cannot establish how features were selected or whether time-dependent neighbors leaked future information. Fit scaling, feature selection and SMOTE on training data only. Record time cutoffs and positive-label mapping before reporting F1 or average precision. Treat predictions as review signals.

### Feature Engineering
- 165 features per transaction (93 local + 72 aggregated neighborhood features)
- Top 80 features selected by importance for inference
- StandardScaler normalization
- SMOTE for class imbalance during training

### Graph Heuristics (Approach 3)
Beyond ML scores, the system applies graph heuristics:
- **Peeling Chain Detection** — common in mixer/tumbler services
- **Fan-In / Fan-Out Detection** — suspicious consolidation patterns

---

## 🔑 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/predict/dataset/{txid}` | Predict single transaction from dataset |
| `POST` | `/api/predict/batch` | Batch prediction for multiple TXIDs |
| `GET` | `/api/predict/unknown` | Predict all unknown transactions |
| `GET` | `/api/predict/model/stats` | Model performance metrics |
| `POST` | `/api/trace/address` | Trace a real Bitcoin address |
| `GET` | `/api/trace/history` | Address trace history |
| `GET` | `/api/graph/dataset/{txid}` | Get transaction graph |
| `GET` | `/api/dataset/stats` | Dataset statistics |
| `GET` | `/api/dataset/timeline` | Transaction timeline by timestep |
| `GET` | `/api/report/clusters` | All cluster reports |

Full interactive docs available at `/docs` when the backend is running.

---

## ⚠️ Limitations (Free Tier)

- **RAM**: Render free tier has 512 MB RAM. The full `elliptic_txs_features.csv` (660 MB) cannot be loaded, so full-feature dataset routes are unavailable. ML predictions using pre-processed data work fine.
- **Sleep**: Render free tier sleeps after 15 min of inactivity — cold start ~30 seconds.
- **SQLite**: Address trace history is stored in SQLite (ephemeral on Render free tier — resets on redeploy).

---

## 📝 License

MIT License — feel free to use, modify, and distribute.

---

## 🙏 Acknowledgements

- [Elliptic](https://www.elliptic.co/) for the Bitcoin transaction dataset
- [blockchain.com](https://www.blockchain.com/api) for the live transaction API
- [Bitcoin Abuse Database](https://www.bitcoinabuse.com/) for abuse reporting data

## Evaluate frozen scores locally

Install scikit-learn. Put train_top80.csv and test_top80.csv under backend/data. Export one txid,score row per test transaction with a header, using scores for binary_label 1 from a frozen model. Keep exports outside version control. Run `python evaluate_scores.py path/to/scores.csv`. The command checks split IDs, aligns by transaction ID, reports average precision (non-interpolated), class-1 F1 at 0.5 and a confusion matrix with true rows and predicted columns ordered 0,1. Fit preprocessing, feature selection and resampling on training data only. IDs cannot establish temporal separation or rule out graph leakage. CI uses invented scores to verify arithmetic only. A risk score cannot establish wrongdoing.
