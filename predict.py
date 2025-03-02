import pickle
import numpy as np

import pickle

with open('model_rf.pkl', 'rb') as f:
    model = pickle.load(f)  


def predict_score(features):
    prediction = model.predict([features])[0]
    status = "Lulus" if prediction >= 75 else "Tidak Lulus"
    return prediction, status

# File: app.py
import streamlit as st
import numpy as np
from predict import predict_score

st.title("Prediksi Nilai Matematika Siswa")