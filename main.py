import io
from io import BytesIO
import streamlit as st
from PIL import Image
import pandas as pd

st.set_page_config(page_title="Simple File Converter", layout="centered")
st.title("🧰 Misbah's File Converter (uv + Streamlit)")

tab1, tab2 = st.tabs(["🖼️ Image Converter", "📊 CSV ↔ Excel"])

# Image Converter
with tab1:
    uploaded = st.file_uploader("Upload Image", type=["png", "jpg", "jpeg", "webp"])
    target_fmt = st.selectbox("Convert to", ["png", "jpg", "jpeg", "webp"])

    if uploaded and st.button("Convert"):
        img = Image.open(uploaded)
        if target_fmt in ("jpg", "jpeg") and img.mode != "RGB":
            img = img.convert("RGB")
        buffer = BytesIO()
        img.save(buffer, format="JPEG" if target_fmt in ("jpg", "jpeg") else target_fmt.upper())
        buffer.seek(0)
        st.download_button("Download", buffer, f"converted.{target_fmt}")

# CSV to Excel Converter
with tab2:
    file = st.file_uploader("Upload CSV or Excel", type=["csv", "xlsx"], key="csv_excel")
    if file:
        if file.name.endswith(".csv"):
            df = pd.read_csv(file)
            if st.button("Convert to Excel"):
                out = BytesIO()
                with pd.ExcelWriter(out, engine="openpyxl") as writer:
                    df.to_excel(writer, index=False)
                out.seek(0)
                st.download_button("Download Excel", out, "converted.xlsx")
        elif file.name.endswith(".xlsx"):
            df = pd.read_excel(file)
            if st.button("Convert to CSV"):
                csv_bytes = df.to_csv(index=False).encode("utf-8")
                st.download_button("Download CSV", csv_bytes, "converted.csv")
