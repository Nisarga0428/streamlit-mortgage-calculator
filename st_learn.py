import streamlit as st
import pandas as pd
import numpy as np

import streamlit as st

st.title("Home Page")
st.write("Welcome to the app")

st.title("Random Data Chart")

chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=["a", "b", "c"]
)

st.write(chart_data)

st.line_chart(chart_data)
st.bar_chart(chart_data)

# st.write("Hello World")
# x = st.text_input("Favourite movie?")
# st.write(f"Your favorite movie is: {x}")
# is_clicked = st.button("Click Me")
# st.write("## This is a H2 title!")

