# 🚀 MLOps Trading Signal Pipeline

A production-ready **batch MLOps pipeline** that generates trading signals from market data.
Designed to demonstrate **reproducibility, observability, and deployment readiness**.

---

## ✨ Key Features

* 🔁 **Deterministic runs** using config + random seed
* 📊 **Structured metrics & logging** for observability
* 🐳 **Docker support** for one-command execution
* ⚠️ **Robust error handling** with clear failure reports

---

## 📁 Project Structure

```
.
├── run.py            # Main pipeline script
├── config.yaml       # Configuration file
├── data.csv          # Sample dataset
├── requirements.txt  # Dependencies
├── Dockerfile        # Container setup
├── metrics.json      # Output metrics (generated)
├── run.log           # Logs (generated)
```

---

## ⚙️ How to Run Locally

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run the pipeline

```
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

---

## 🐳 Run with Docker

### Build image

```
docker build -t mlops-pipeline .
```

### Run container

```
docker run --rm mlops-pipeline
```

👉 This will:

* Process the dataset
* Generate `metrics.json` and `run.log`
* Print results to the console

---

## ⚙️ Configuration

Edit `config.yaml`:

```yaml
seed: 42
window: 5
version: "v1.0.0"
```

---

## 📊 Output Example

### ✅ Success

```json
{
  "version": "v1.0.0",
  "rows_processed": 10000,
  "metric": "signal_rate",
  "value": 0.503,
  "latency_ms": 107,
  "seed": 42,
  "status": "success"
}
```

### ❌ Error

```json
{
  "version": "v1.0.0",
  "status": "error",
  "error_message": "Column 'close' not found"
}
```

---

## 🧠 Pipeline Overview

1. **Load Config** → validate parameters
2. **Set Seed** → ensure reproducibility
3. **Load Data** → validate dataset
4. **Rolling Mean** → compute moving average
5. **Signal Generation** →

   ```
   signal = 1 if close > rolling_mean else 0
   ```
6. **Metrics Calculation** → performance tracking
7. **Output** → save JSON + logs

---

## ⚠️ Error Handling

Handles:

* Missing files
* Empty datasets
* Invalid configs
* Missing columns

All errors are:

* Logged in `run.log`
* Returned in `metrics.json`

---

## 💡 Why This Project?

This project demonstrates:

* Real-world **MLOps practices**
* Clean, production-style pipeline design
* Readiness for **scaling and deployment**

---


---

