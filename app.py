
# === KODE app.py VERSION FIX ===
import streamlit as st
import pandas as pd
import pickle

with open('best_model.pkl','rb') as f:
    model = pickle.load(f)

with open('model_columns.pkl','rb') as f:
    training_columns = pickle.load(f)

# ... (ISI APP.PY SESUAI YANG SUDAH AKU KASIH)
