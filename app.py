import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Deteksi Risiko Dropout", page_icon="🎓")
model = joblib.load("model/model.joblib")
st.title("🎓 Deteksi Risiko Dropout")
st.caption("Jaya Jaya Institut. Isi data siswa setelah semester 2. Hasil adalah alat bantu, bukan keputusan akhir.")

x = {}
for col, s, label in zip(st.columns(2), ["1st", "2nd"], ["Semester 1", "Semester 2"]):
    with col:
        st.subheader(label)
        p = f"Curricular_units_{s}_sem_"
        x[p + "enrolled"] = st.number_input("Mata kuliah diambil", 0, 30, 6, key=s + "e")
        x[p + "approved"] = st.number_input("Mata kuliah lulus", 0, 30, 5, key=s + "a")
        x[p + "grade"] = st.number_input("Nilai rata-rata (0-20)", 0.0, 20.0, 12.0, key=s + "g")

st.subheader("Profil siswa")
yn = {"Ya": 1, "Tidak": 0}
x["Tuition_fees_up_to_date"] = yn[st.radio("Biaya kuliah lancar?", yn, horizontal=True)]
x["Debtor"] = yn[st.radio("Memiliki utang?", yn, index=1, horizontal=True)]
x["Scholarship_holder"] = yn[st.radio("Penerima beasiswa?", yn, index=1, horizontal=True)]
x["Gender"] = {"Perempuan": 0, "Laki-laki": 1}[st.radio("Jenis kelamin", ["Perempuan", "Laki-laki"], horizontal=True)]
x["Age_at_enrollment"] = st.number_input("Usia saat mendaftar", 17, 70, 20)
x["Admission_grade"] = st.number_input("Nilai masuk (0-200)", 0.0, 200.0, 127.0)

if st.button("Prediksi", type="primary"):
    risk = model.predict_proba(pd.DataFrame([x])[model.feature_names_in_])[0, 1]
    st.metric("Probabilitas dropout", f"{risk:.0%}")
    st.progress(float(risk))
    if risk >= 0.5:
        st.error("Risiko tinggi: jadwalkan bimbingan.")
    else:
        st.success("Risiko rendah: pantau seperti biasa.")
