# Mini-Project-A-Generative-Abstract-Poster
# 🎨 Generative Abstract Poster — Step 1

Create your own **data-driven abstract art poster** using randomness, geometry, and reproducible parameters.  
This is the **Streamlit version** of *Step 1: Draft*, from the “Arts & Advanced Big Data” course project.

---

## 🌈 Project Overview
This project demonstrates the principles of **generative art** through Python programming — using randomness, mathematical shapes, and visual layering to create unique, reproducible posters.  
It’s a great introduction to:
- Lists and loops  
- Random functions  
- Custom functions  
- Visualization with **Matplotlib**  
- Interactive UI with **Streamlit**

Each time you press **“Generate Poster”**, a new composition is produced using your selected parameters.

---

## 🧩 Features
- Adjustable parameters (layers, wobble, radius range, random seed)  
- Reproducible random generation  
- Random color palettes  
- Layered abstract “blob” shapes  
- Customizable title and subtitle  
- Instant display in Streamlit

---

## 🧠 How It Works
1. Each *blob* is a noisy circle (a “wobbly” polygon) generated using sine and cosine waves.  
2. Colors are selected randomly from a generated palette.  
3. The poster is layered by drawing multiple translucent blobs.  
4. Changing the **random seed** ensures reproducibility — same seed → same artwork.

---

## ⚙️ Installation & Run

### 1️⃣ Clone or copy this repository  
```bash
git clone https://github.com/yourusername/generative-poster-step1.git
cd generative-poster-step1
