import streamlit as st
import numpy as np
from predict import predict_score

st.title("Prediksi Nilai Matematika Siswa")


gender = st.selectbox("Gender", ["Laki-laki", "Perempuan"])
part_time_job = st.checkbox("Punya Pekerjaan Paruh Waktu")
absence_days = st.number_input("Jumlah Hari Absen", min_value=0)
extracurricular = st.checkbox("Ikut Ekstrakurikuler")
weekly_study = st.number_input("Jam Belajar Mandiri per Minggu", min_value=0)
career = st.selectbox("Cita-cita", ["Doctor", "Lawyer", "Artist", "Unknown", "Government Officer"])
english = st.slider("Nilai Bahasa Inggris", 0, 100)
biology = st.slider("Nilai Biologi", 0, 100)
chemistry = st.slider("Nilai Kimia", 0, 100)
physics = st.slider("Nilai Fisika", 0, 100)
history = st.slider("Nilai Sejarah", 0, 100)
geography = st.slider("Nilai Geografi", 0, 100)


gender_map = {"Laki-laki": 1, "Perempuan": 0}
career_map = {"Lawyer": 1, "Doctor": 0, "Government Officer": 2, "Artist": 3, "Unknown": 4}

features = [
    gender_map[gender],
    int(part_time_job),
    absence_days,
    int(extracurricular),
    weekly_study,
    career_map[career],
    english,
    biology,
    chemistry,
    physics,
    history,
    geography
]

if st.button("Prediksi Nilai"):
    score, status = predict_score(features)
    st.write(f"Prediksi Nilai Matematika: {score:.2f}")
    st.write(f"Status: {status}")
