# =====================================================
# Project: Generative Abstract Poster — Step 1 (Streamlit Version)
# =====================================================

import streamlit as st
import random, math
import numpy as np
import matplotlib.pyplot as plt
from typing import Tuple, Callable, Optional, List

# -------------------------------
# Palette: simple random colors
# -------------------------------
def random_palette(k: int = 6) -> List[Tuple[float, float, float]]:
    return [(random.random(), random.random(), random.random()) for _ in range(k)]

# -------------------------------
# Geometry: wobbly blob
# -------------------------------
def blob(center=(0.5, 0.5), r=0.3, points=220, wobble=0.15):
    angles = np.linspace(0, 2 * math.pi, points)
    radii = r * (1 + wobble * (np.random.rand(points) - 0.5))
    x = center[0] + radii * np.cos(angles)
    y = center[1] + radii * np.sin(angles)
    return x, y

# -------------------------------
# Poster Generator
# -------------------------------
def generate_poster(
    seed: int,
    n_layers: int,
    wobble: float,
    radius_range: Tuple[float, float],
    figsize: Tuple[int, int],
    background: Tuple[float, float, float],
    title: str,
    subtitle: Optional[str]
):
    random.seed(seed)
    np.random.seed(seed)

    fig = plt.figure(figsize=figsize)
    ax = plt.gca()
    ax.axis("off")
    ax.set_facecolor(background)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)

    palette = random_palette(6)

    for _ in range(n_layers):
        cx, cy = random.random(), random.random()
        rr = random.uniform(*radius_range)
        x, y = blob(center=(cx, cy), r=rr, wobble=wobble)
        ax.fill(x, y, color=random.choice(palette),
                alpha=random.uniform(0.25, 0.6), edgecolor=(0, 0, 0, 0))

    ax.text(0.05, 0.95, title, fontsize=18, weight='bold', transform=ax.transAxes)
    if subtitle:
        ax.text(0.05, 0.91, subtitle, fontsize=11, transform=ax.transAxes)

    return fig

# -------------------------------
# Streamlit UI
# -------------------------------
st.title("🎨 Generative Abstract Poster — Step 1")

st.sidebar.header("🎛 Controls")
seed = st.sidebar.number_input("Random Seed", 0, 9999, 0)
n_layers = st.sidebar.slider("Layers", 3, 15, 8)
wobble = st.sidebar.slider("Wobble", 0.0, 0.4, 0.15, 0.01)
rmin, rmax = st.sidebar.slider("Radius Range", 0.05, 0.6, (0.15, 0.45), 0.01)
title = st.sidebar.text_input("Poster Title", "Generative Poster — Step 1")
subtitle = st.sidebar.text_input("Subtitle", "Beginner Draft")

if st.button("Generate Poster"):
    fig = generate_poster(
        seed=seed,
        n_layers=n_layers,
        wobble=wobble,
        radius_range=(rmin, rmax),
        figsize=(7, 10),
        background=(0.98, 0.98, 0.97),
        title=title,
        subtitle=subtitle
    )
    st.pyplot(fig)
