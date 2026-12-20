"""Skyscrap Measure - Visual Pixel Ruler Overlay, Trigonometry & EXIF."""

from __future__ import annotations

import math

import streamlit as st
from PIL import ExifTags, Image, ImageDraw

st.set_page_config(page_title="Skyscrap Measure", layout="wide")


def estimate_height_from_pixels(object_pixels: float, object_real_m: float, building_pixels: float) -> float:
    return building_pixels * (object_real_m / object_pixels)


def estimate_height_trigonometry(distance_m: float, angle_deg: float, eye_height_m: float) -> float:
    return distance_m * math.tan(math.radians(angle_deg)) + eye_height_m


with st.sidebar:
    st.header("Skyscrap Measure")
    st.write("Measure building height using visual pixel rulers on uploaded photos, trigonometry, or EXIF metadata.")

st.title("Skyscrap Measure - Building Height Estimator")

tab_vis, tab_trig, tab_exif = st.tabs(["Visual Photo Ruler", "Trigonometry Method", "Image EXIF Inspector"])

with tab_vis:
    uploaded_photo = st.file_uploader("Upload Building Photo (optional for visual ruler)", type=["jpg", "jpeg", "png"], key="vis_up")
    if uploaded_photo is not None:
        img = Image.open(uploaded_photo).convert("RGB")
        w, h_px = img.size
        c_ctrl, c_img = st.columns([1.0, 1.3])
        with c_ctrl:
            ref_top = st.slider("Reference Top (y px)", 0, h_px, int(h_px * 0.78))
            ref_bot = st.slider("Reference Bottom (y px)", 0, h_px, int(h_px * 0.90))
            ref_real = st.number_input("Reference Real Height (m)", min_value=0.1, value=2.0)
            bld_top = st.slider("Building Top (y px)", 0, h_px, int(h_px * 0.08))
            bld_bot = st.slider("Building Base (y px)", 0, h_px, int(h_px * 0.90))

            obj_px = max(1, abs(ref_bot - ref_top))
            bld_px = max(1, abs(bld_bot - bld_top))
            est_h = estimate_height_from_pixels(obj_px, ref_real, bld_px)
            st.metric("Estimated Building Height", f"{est_h:.2f} m")
            st.caption(f"Reference: {obj_px} px | Building: {bld_px} px")

        with c_img:
            draw = ImageDraw.Draw(img)
            draw.line([(0, ref_top), (w, ref_top)], fill=(0, 229, 255), width=3)
            draw.line([(0, ref_bot), (w, ref_bot)], fill=(0, 229, 255), width=3)
            draw.line([(0, bld_top), (w, bld_top)], fill=(239, 68, 68), width=4)
            draw.line([(0, bld_bot), (w, bld_bot)], fill=(239, 68, 68), width=4)
            st.image(img, caption="Cyan = Reference Object | Red = Building Bounds", use_container_width=True)
    else:
        with st.container(border=True):
            c1, c2, c3 = st.columns(3)
            obj_px = c1.number_input("Reference Object Height (pixels)", min_value=1.0, value=120.0)
            obj_m = c2.number_input("Reference Object Real Height (meters)", min_value=0.1, value=2.0)
            bld_px = c3.number_input("Building Height in Image (pixels)", min_value=1.0, value=2400.0)
            if st.button("Calculate Height", type="primary"):
                h = estimate_height_from_pixels(obj_px, obj_m, bld_px)
                st.metric("Estimated Building Height", f"{h:.2f} m")

with tab_trig:
    with st.container(border=True):
        c1, c2, c3 = st.columns(3)
        dist_m = c1.number_input("Horizontal Distance to Building (m)", min_value=1.0, value=150.0)
        ang_deg = c2.slider("Elevation Angle to Top (degrees)", min_value=1.0, max_value=89.0, value=48.0)
        eye_m = c3.number_input("Observer Eye Height (m)", min_value=0.0, value=1.7)
        if st.button("Calculate Height (Trigonometry)", type="primary"):
            st.metric("Estimated Building Height", f"{estimate_height_trigonometry(dist_m, ang_deg, eye_m):.2f} m")

with tab_exif:
    uploaded = st.file_uploader("Upload Building Photo for EXIF", type=["jpg", "jpeg", "png"], key="exif_up")
    if uploaded is not None:
        img = Image.open(uploaded)
        exif_raw = img.getexif()
        if exif_raw:
            st.json({ExifTags.TAGS.get(k, str(k)): str(v) for k, v in exif_raw.items()})
        else:
            st.info("No EXIF metadata embedded in this image.")
