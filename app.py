from pathlib import Path
import json
import streamlit as st
import pandas as pd

def main():
    folder=Path(__file__).resolve().parent/"hasil_eas"
    st.set_page_config(page_title="Hasil kampanye deposito",layout="wide")
    st.title("Kampanye deposito berjangka")
    halaman=st.sidebar.radio("Halaman",["Eksplorasi data","Evaluasi model"])
    if halaman=="Eksplorasi data":
        st.header("Distribusi langganan deposito")
        st.dataframe(pd.read_csv(folder/"distribusi.csv"),hide_index=True)
        fitur=st.selectbox("Kelompok pada data latih",["poutcome","job"])
        tabel=pd.read_csv(folder/(fitur+".csv")).set_index(fitur)
        st.bar_chart(tabel["Persentase yes"],y_label="Observasi yes (%)")
        st.dataframe(tabel)
    else:
        hasil=json.loads((folder/"evaluasi.json").read_text())
        st.header("Evaluasi pada 8.238 observasi terakhir")
        st.write(f"Model terpilih: {hasil['model']} · Pembobotan: {hasil['bobot']} · Ambang: {hasil['ambang']:.4f}")
        kolom=st.columns(6)
        for c,(k,v) in zip(kolom,hasil["metrik"].items()):c.metric(k,f"{v:.3f}")
        a,b=st.columns(2)
        a.image(str(folder/"confusion.png"),caption="Confusion matrix data uji")
        b.image(str(folder/"pr.png"),caption="Kurva precision–recall")
        st.subheader("Perbandingan validasi kronologis")
        st.dataframe(pd.read_csv(folder/"validasi.csv"),hide_index=True)
        st.subheader("Kontribusi atribut terhadap AP")
        st.dataframe(pd.read_csv(folder/"atribut.csv"),hide_index=True)
main()
