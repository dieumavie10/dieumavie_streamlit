import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly
import plotly.express as px

st.title("SECTIONS REGROUPÉES")
with st.container() :
    st.header("Caractéristiques sociodémographiques des ménages", width=2000)
    tab1 = st.tabs(["Répartition des ménages par quartier", "Informations relatives à l'âge du CM", "Répartition des répondants par sexe", "Taille des ménages",
                    "Proportion des CM suivant le niveau d'instruction", "Revenu mensuel moyen des ménages", "Principales sources de revenu du ménage"], width=1500)
    with tab1[0]:
        col1, col2=st.columns(2, width=900)
        with col1 :
            base=pd.read_excel("BASE_vf _streamlit.xlsx")
            nb_quartiers=base['Q0.2  Quartier'].value_counts().reset_index()
            nb_quartiers.columns=["Quartier", "Nombre"]
            fig=px.pie(nb_quartiers, values='Nombre', names="Quartier", hole=0.4)
            st.plotly_chart(fig)
        with col2 :
            base=pd.read_excel("BASE_vf _streamlit.xlsx")
            x=pd.crosstab(base['Q0.6  Sexe du répondant'], columns=base['Q0.2  Quartier'])
            st.write(x)
            
   

    
    
