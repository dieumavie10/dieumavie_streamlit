import streamlit as st
import pandas as pd
with st.container(width=3000):
    st.title("Fichier de données de l'enquête réalisée auprès des habitants de quartiers Kokoro (1,2,3)")
    base=pd.read_excel("BASE_vf _streamlit.xlsx")
    base
       
            
