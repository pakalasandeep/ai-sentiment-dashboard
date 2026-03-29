# AI Customer Sentiment Analysis Dashboard

## Overview
This project uses BERT for sentiment analysis and provides a dashboard for visualization.

## Features
- NLP preprocessing
- BERT-based sentiment classification
- FastAPI backend
- Streamlit dashboard

## How to Run

### Install dependencies
pip install -r requirements.txt

### Train model
cd model
python train.py

### Run backend
cd backend
uvicorn app:app --reload

### Run dashboard
cd frontend
streamlit run dashboard.py