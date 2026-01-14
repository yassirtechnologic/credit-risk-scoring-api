# Credit Risk Scoring API

Sistema de scoring crediticio basado en Machine Learning, expuesto mediante una API REST desarrollada con FastAPI y desplegable vía Docker.

---

## 🚀 Features
- Modelo de scoring entrenado con Logistic Regression
- Preprocesamiento automático (scaling + encoding)
- API REST con FastAPI
- Documentación Swagger automática
- Docker-ready
- Tests automatizados con Pytest

---

## 🧠 Modelo de Machine Learning
- Algoritmo: Logistic Regression
- Dataset: German Credit Dataset
- Métrica principal: ROC-AUC
- Output:
  - Riesgo (Good / Bad)
  - Probabilidad de riesgo
  - Credit score normalizado (0–100)

---

## 🛠️ Stack Tecnológico
- Python 3.12
- Pandas / NumPy
- Scikit-learn
- FastAPI
- Docker
- Pytest

---

## 📦 Instalación local

```bash
python -m venv venv
# Linux / Mac
source venv/bin/activate
# Windows
venv\Scripts\activate

pip install -r requirements.txt
uvicorn src.api.main:app --reload
