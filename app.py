"""Skyscrap Measure - Building Height Estimator (Streamlit)."""

from __future__ import annotations

import math

import streamlit as st
from PIL import ExifTags, Image

st.set_page_config(page_title="Skyscrap Measure", layout="wide")


def estimate_height_from_pixels(object_pixels: float, object_real_m: float, building_pixels: float) -> float:
    scale_m_per_px = object_real_m / object_pixels
    return building_pixels * scale_m_per_px


def estimate_height_trigonometry(distance_m: float, angle_deg: float, eye_height_m: float) -> float:
    return distance_m * math.tan(math.radians(angle_deg)) + eye_height_m


with st.sidebar:
    st.header("Skyscrap Measure")
    st.write("Estimate skyscraper or building height using reference-object pixel scaling or clinometer trigonometry.")

st.title("Skyscrap Measure - Building Height Estimator")

tab_px, tab_trig, tab_exif = st.tabs(["Reference Pixel Method", "Trigonometry Method", "Image EXIF Inspector"])

with tab_px:
    with st.container(border=True):
        c1, c2, c3 = st.columns(3)
        obj_px = c1.number_input("Reference Object Height (pixels)", min_value=1.0, value=120.0)
        obj_m = c2.number_input("Reference Object Real Height (meters)", min_value=0.1, value=2.0)
        bld_px = c3.number_input("Building Height in Image (pixels)", min_value=1.0, value=2400.0)

        if st.button("Calculate Height (Pixels)", type="primary"):
            h = estimate_height_from_pixels(obj_px, obj_m, bld_px)
            m1, m2 = st.columns(2)
            m1.metric("Estimated Building Height", f"{h:.2f} m")
            m2.metric("Scale Factor", f"{(obj_m / obj_px):.4f} m/px")

with tab_trig:
    with st.container(border=True):
        c1, c2, c3 = st.columns(3)
        dist_m = c1.number_input("Horizontal Distance to Building (m)", min_value=1.0, value=150.0)
        ang_deg = c2.slider("Elevation Angle to Top (degrees)", min_value=1.0, max_value=89.0, value=48.0)
        eye_m = c3.number_input("Observer Eye Height (m)", min_value=0.0, value=1.7)

        if st.button("Calculate Height (Trigonometry)", type="primary"):
            h_trig = estimate_height_trigonometry(dist_m, ang_deg, eye_m)
            st.metric("Estimated Building Height", f"{h_trig:.2f} m")

with tab_exif:
    uploaded = st.file_uploader("Upload Building Photo (JPG/PNG)", type=["jpg", "jpeg", "png"])
    if uploaded is not None:
        img = Image.open(uploaded)
        st.image(img, width=380)
        exif_raw = img.getexif()
        if exif_raw:
            exif_dict = {ExifTags.TAGS.get(k, str(k)): str(v) for k, v in exif_raw.items()}
            st.json(exif_dict)
        else:
            st.info("No EXIF metadata embedded in this image.")
