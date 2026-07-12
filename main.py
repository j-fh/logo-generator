import subprocess
import streamlit as st
from pathlib2 import Path
import os
from PIL import Image

# ––––––––––––––––––

tmp_png = Path("tmp.png")

st.set_page_config(page_title="JFH Logo Gen", page_icon="🖼️")
st.title("JFH-Logo Generator")
st.logo(Image.open("logo.png"), size="large")

@st.dialog("Vorschau")
def download():
    st.container(horizontal_alignment="center", border=True).image(preview)
    with st.container(horizontal=True):
        if st.download_button("Herunterladen", data=open("tmp.png", "rb"), file_name="logo.png"):
            tmp_png.unlink()
            st.rerun()
        if st.button("Löschen"):
            tmp_png.unlink()
            st.rerun()

def add_padding():
    global preview
    image = Image.open("tmp.png")
    width, height = image.size
    new_width = width + padding_px
    new_height = height + padding_px
    result = Image.new(image.mode, (new_width, new_height))
    preview = Image.new(image.mode, (new_width, new_height), (50, 0, 0))
    result.paste(image, (padding_px_sgl, padding_px_sgl))
    preview.paste(image, (padding_px_sgl, padding_px_sgl))
    result.save("tmp.png")

def svg2png():
    image = Image.open()

base_svg = Path("base.svg").read_text()

if tmp_png.is_file():
    with st.container(horizontal=True, vertical_alignment="center", border=True, width="content"):
        st.info("Datei im Puffer gefunden.", icon="ℹ️")
        if st.download_button("Herunterladen", data=open("tmp.png", "rb"), file_name="logo.png"):
            tmp_png.unlink()
            st.rerun()
        if st.button("Löschen"):
            tmp_png.unlink()
            st.rerun()

with st.form("Form"):
    with st.container(horizontal=True):
        color = st.color_picker("Farbe", value="#FF0000")
        resolution = st.number_input("Höhe (px)", min_value=32, max_value=8192, value=512)
    padding = st.slider("Padding", min_value=0.0, max_value=0.8, step=0.05, value=0.25, format="percent")
    if st.form_submit_button("Bestätigen"):
        svg_edited = base_svg.replace("#FF0000", color)
        Path("tmp.svg").write_text(svg_edited)
        logo_height = round(resolution - resolution * padding)
        print(padding)
        padding_px = round((resolution * padding))
        padding_px_sgl = round(padding_px / 2)
        inkscape_commands = [
            "inkscape",
            "tmp.svg",
            "--export-type=png",
            f"--export-height={logo_height}",
            "--export-filename=tmp.png"
        ]
        subprocess.run(inkscape_commands)
        Path("tmp.svg").unlink()
        add_padding()
        download()