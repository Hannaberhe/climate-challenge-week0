import streamlit as st

st.title("Climate Challenge Week 0")
st.write("Hello 🌸, Streamlit is working!")

# Add a slider
number = st.slider("Pick a number", 0, 100, 50)
st.write("You picked:", number)

# Add a chart
import pandas as pd
import numpy as np
chart_data = pd.DataFrame(np.random.randn(20, 3), columns=["A", "B", "C"])
st.line_chart(chart_data)
