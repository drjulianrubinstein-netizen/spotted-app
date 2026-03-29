import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Spotted", layout="centered")

# Connect to Google Sheets
conn = st.connection("gsheets", type=GSheetsConnection)

# Read existing data
df = conn.read(ttl=0) # ttl=0 ensures it pulls fresh data every time

st.title("📍 Spotted")
tab1, tab2, tab3 = st.tabs(["➕ Add Spot", "🗺️ Map", "📚 Library"])

with tab1:
    st.header("Save a New Place")
    with st.form("add_form", clear_on_submit=True):
        url = st.text_input("Paste Link")
        name = st.text_input("Place Name")
        city = st.text_input("City")
        category = st.selectbox("Category", ["Cafe", "Restaurant", "Activity", "Viewpoint"])
        price = st.select_slider("Price", options=["$", "$$", "$$$", "$$$$"])
        desc = st.text_area("Description")
        submit = st.form_submit_button("Spot It!")

        if submit and name:
            new_data = pd.DataFrame([{
                "name": name, "url": url, "city": city, "category": category,
                "price": price, "desc": desc, "lat": 40.71 + (pd.np.random.randn()*0.01),
                "lon": -74.00 + (pd.np.random.randn()*0.01), "date": datetime.now().strftime("%Y-%m-%d")
            }])
            updated_df = pd.concat([df, new_data], ignore_index=True)
            conn.update(data=updated_df)
            st.success("Saved to Google Sheets!")
            st.rerun()

with tab2:
    if not df.empty:
        st.map(df)

with tab3:
    for _, p in df.iterrows():
        st.markdown(f"""<div style="padding:15px; border-radius:10px; background:#1e1e1e; margin-bottom:10px; border:1px solid #333;">
            <h3>{p['name']}</h3><p style="color:#3366FF;">{p['category']} • {p['price']}</p>
            <p>{p['desc']}</p><a href="{p['url']}">Video Link</a></div>""", unsafe_allow_html=True)
