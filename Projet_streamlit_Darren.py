import streamlit as st
from PIL import Image
import pandas as pd
st.title("Application Streamlit : Tableau de bord de suivi des ménages périurbains")
st.subheader("Darren Wesley DIEUMAVIE")
st.write("© Tous droits réservés")
st.sidebar.title("Menude de navigation")
a=st.sidebar.checkbox("Vue d'ensemble")
b=st.sidebar.checkbox("Analyse par variable")
c=st.sidebar.checkbox("Cartographie")
d=st.sidebar.checkbox("À propos")
e=st.sidebar.checkbox("Fichier")
st.image("3d-render-modern-technology-background-with-plexus-design.jpg")
if a :
    st.page_link("pages/vue_ensemble.py", label="Vue d'ensemble", icon="🌎")
if b :
    st.page_link("pages/analyse.py", label="Page d'analyse", icon="📊")
if c :
    st.page_link("pages/carte.py", label="Cartographie des ménages", icon="🗺")
if d :
    st.page_link("pages/apropos.py", label="À propos de l'application", icon="©")
if d :
    st.page_link("pages/apropos.py", label="Fichier de données", icon="📁")


