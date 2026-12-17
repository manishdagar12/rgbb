
import streamlit as st

st.set_page_config(page_title="RGB Color Mixer")

st.title("🎨 RGB Color Mixer")
st.write("Adjust RGB sliders to create your own color.")

# RGB sliders
r = st.slider("Red", 0, 255, 0)
g = st.slider("Green", 0, 255, 0)
b = st.slider("Blue", 0, 255, 0)

# Generate RGB color
color = f"#{r:02x}{g:02x}{b:02x}"

# Display selected color
st.subheader("Your Selected Color")

st.markdown(
    f"""
    <div style="
        background-color: {color};
        height: 150px;
        border-radius: 15px;
        border: 2px solid black;
    "></div>
    """,
    unsafe_allow_html=True
)

st.write("RGB Values:", r, g, b)
st.write("HEX Code:", color)
