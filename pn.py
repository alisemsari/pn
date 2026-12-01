import streamlit as st

# Configuration de la page en mode sombre par défaut
st.set_page_config(
    page_title="Validateur de conditions",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("Validateur de conditions")
st.write("Saisis les valeurs ci-dessous pour vérifier si toutes les conditions sont validées.")

# 1. Saisie des paramètres (3 colonnes pour une lecture claire)
col1, col2, col3 = st.columns(3)

with col1:
    vari = st.number_input("Vari(> 5 et < 9)", value=6.0, step=0.5, format="%.2f")
    var_1 = st.number_input("var-1(> -3 et < 13)", value=2.0, step=0.5, format="%.2f")
    var_2 = st.number_input("var-2(> -5 et < 4)", value=0.0, step=0.5, format="%.2f")

with col2:
    var_3 = st.number_input("var-3(> -8 et < 4)", value=0.0, step=0.5, format="%.2f")
    var_4 = st.number_input("var-4(> -6 et < 7)", value=1.0, step=0.5, format="%.2f")
    w = st.number_input("W(> 6 et < 15)", value=10.0, step=0.5, format="%.2f")

with col3:
    m = st.number_input("M(> 17 et < 54)", value=45.0, step=0.5, format="%.2f")
    m3 = st.number_input("3M(> 10 et < 55)", value=20.0, step=0.5, format="%.2f")

# 2. Vérification des conditions
conditions = {
    "Vari (> 5 et < 9)": (vari > 5) and (vari < 9),
    "var-1 (> -3 et < 13)": (var_1 > -3) and (var_1 < 13),
    "var-2 (> -5 et < 4)": (var_2 > -5) and (var_2 < 4),
    "var-3 (> -8 et < 4)": (var_3 > -8) and (var_3 < 4),
    "var-4 (> -6 et < 7)": (var_4 > -6) and (var_4 < 7),
    "W (> 6 et < 15)": (w > 6) and (w < 15),
    "M (> 17 et < 54)": (m > 17) and (m < 54),
    "3M (> 10 et < 55)": (m3 > 10) and (m3 < 55),
}

all_ok = all(conditions.values())

st.divider()

# 3. Affichage principal OK / NO
if all_ok:
    st.success("✓ OK ")
else:
    st.error("✕ NO ")

# 4. Détail condition par condition
with st.expander("Voir le détail des conditions"):
    for nom_cond, est_valide in conditions.items():
        if est_valide:
            st.write(f"- **{nom_cond}** : OK")
        else:
            st.write(f"- **{nom_cond}** : NO")