# Skyscrap Measure - Building Height Estimator

## About Project

Skyscrap Measure estimates skyscraper and building heights using three complementary methods: an interactive **Visual Photo Ruler** that overlays cyan reference bounds and red building bounds directly on uploaded photos (`PIL.ImageDraw`), a **Clinometer Trigonometry** calculator, and an **Image EXIF Inspector**.

## Key Features

- **reference_pixels / reference_real_m:** Pixel span and known physical height of a reference object in the frame.
- **building_pixels:** Measured vertical pixel span of the target structure.
- **distance_m / elevation_deg:** Horizontal distance and clinometer angle for trigonometric height estimation.
- **exif_metadata:** Embedded camera focal length and sensor tags extracted via Pillow.

## Potential Applications

- Field height estimation for architecture, surveying, and urban photography.
- Interactive photogrammetry and trigonometry demonstration.

## Learning Objectives

- Implement pixel-to-meter scaling and trigonometric height estimation in Python.
- Render live visual alignment guides on uploaded images using `PIL.ImageDraw`.

## Project Characteristics

- **Methods:** Visual Pixel Ruler, Clinometer Trigonometry, EXIF Inspection
- **Domain:** Photogrammetry, Surveying, and Computer Vision

This project is structured for reproducible exploration and clean deployment on Streamlit Community Cloud.

## Live App

[https://anand0295-skyscrap-measure-app-nzlb1x.streamlit.app/](https://anand0295-skyscrap-measure-app-nzlb1x.streamlit.app/)
