import streamlit as st
import pandas as pd
import json
from src.packing.models import Item, Container
from src.packing.optimizer import optimize
from src.packing.visualize import fig_container

st.set_page_config(page_title="Packing Optimizer", layout="wide")

st.title("Optimisation de rangement de colis (MVP)")

with st.sidebar:
    st.header("Conteneur")
    c_len = st.number_input("Longueur interne (cm)", min_value=1.0, value=120.0, step=1.0)
    c_wid = st.number_input("Largeur interne (cm)", min_value=1.0, value=80.0, step=1.0)
    c_hei = st.number_input("Hauteur interne (cm)", min_value=1.0, value=100.0, step=1.0)
    c_wgt = st.number_input("Charge max (kg)", min_value=1.0, value=500.0, step=1.0)
    container = Container("C1", c_len, c_wid, c_hei, c_wgt)

if "items" not in st.session_state:
    st.session_state["items"] = []

st.subheader("Ajouter un colis")
with st.form("add_item_form", clear_on_submit=True):
    col1,col2,col3,col4,col5 = st.columns(5)
    with col1:
        item_id = st.text_input("ID", value=f"Item{len(st.session_state['items'])+1}")
    with col2:
        L = st.number_input("L (cm)", min_value=0.1, value=30.0, step=0.1, key="L")
    with col3:
        W = st.number_input("l (cm)", min_value=0.1, value=20.0, step=0.1, key="W")
    with col4:
        H = st.number_input("h (cm)", min_value=0.1, value=15.0, step=0.1, key="H")
    with col5:
        P = st.number_input("Poids (kg)", min_value=0.1, value=5.0, step=0.1, key="P")
    can_rotate = st.checkbox("Rotation autorisée", value=True)
    submitted = st.form_submit_button("Ajouter")
    if submitted:
        st.session_state["items"].append(Item(item_id, L, W, H, P, can_rotate))

st.subheader("Liste des colis")
if st.session_state["items"]:
    df = pd.DataFrame([{
        "id": it.id, "L": it.length, "l": it.width, "h": it.height, "poids": it.weight, "rot": it.can_rotate
    } for it in st.session_state["items"]])
    st.dataframe(df, use_container_width=True)

    left, mid, right = st.columns([1,1,2])
    with left:
        if st.button("Vider la liste"):
            st.session_state["items"] = []
            st.experimental_rerun()
    with mid:
        run = st.button("Optimiser")
    with right:
        st.caption("Heuristique: tri par volume + points extrêmes (MVP).")

    if run:
        items = st.session_state["items"]
        result = optimize(items, container, mode="heuristic")
        placements = result["placements"]
        unplaced = result["unplaced"]
        stats = result["stats"]

        st.subheader("Résultats")
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Colis total", stats["total_items"])
        c2.metric("Placés", stats["placed_items"])
        c3.metric("Non placés", stats["unplaced_items"])
        c4.metric("Taux de remplissage", f"{stats['fill_ratio_pct']:.1f}%")

        df_p = pd.DataFrame([{
            "item_id": p.item_id, "x": p.x, "y": p.y, "z": p.z,
            "dx": p.dx, "dy": p.dy, "dz": p.dz
        } for p in placements])
        st.markdown("**Placements**")
        st.dataframe(df_p, use_container_width=True)

        if unplaced:
            st.error(f"{len(unplaced)} colis non placés : " + ", ".join([u.id for u in unplaced]))

        st.markdown("**Visualisation 3D du conteneur**")
        fig = fig_container(container, placements)
        st.plotly_chart(fig, use_container_width=True)

        export_col1, export_col2 = st.columns(2)
        with export_col1:
            csv = df_p.to_csv(index=False).encode("utf-8")
            st.download_button("Télécharger placements (CSV)", csv, file_name="placements.csv", mime="text/csv")
        with export_col2:
            payload = {
                "container": container.__dict__,
                "placements": [p.__dict__ for p in placements],
                "stats": stats
            }
            json_bytes = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
            st.download_button("Télécharger résultats (JSON)", json_bytes, file_name="resultats.json", mime="application/json")
else:
    st.info("Ajoute au moins un colis pour lancer l'optimisation.")
