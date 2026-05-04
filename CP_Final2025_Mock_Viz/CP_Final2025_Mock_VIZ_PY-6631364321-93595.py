import streamlit as st
import pandas as pd
import pydeck as pdk

# Fix here
st.title("Example Dashboard")

st.header("Data Summary")

df = pd.read_csv("./data/mock_hotel.csv", index_col=0)

scatter_layer = pdk.Layer(
    "ScatterplotLayer",
    df,
    get_position=['longitude', 'latitude'],
    get_color=[0, 0, 255, 160],
    get_radius=100,
    pickable=True,      
)

view_state = pdk.ViewState(
    latitude=13.76,
    longitude=100.56,
    zoom=12,
    pitch=0
)

st.pydeck_chart(
    pdk.Deck(
        layers=[scatter_layer],
        initial_view_state=view_state,
        map_style='light',
        tooltip={"text": "{name} | {price} baht"}
    ),
    height=400
)

st.dataframe(df)

# Fix here
st.write("Lowest Price: ", df['price'].min())
