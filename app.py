import cv2
import streamlit as st
import numpy as np
import pandas as pd
from fer.fer import FER

# ----------------- PAGE CONFIG -----------------
st.set_page_config(page_title="🎭 Emotion Detection App", page_icon="🎭", layout="wide")

st.markdown(
    """
    <h1 style='text-align: center; color: #4CAF50;'>🎭 Real-Time Emotion Detection</h1>
    <p style='text-align: center; font-size: 18px;'>
    Detect emotions live from your webcam using AI 🤖
    </p>
    """,
    unsafe_allow_html=True,
)

# ----------------- SIDEBAR -----------------
st.sidebar.header("⚙️ Controls")

run = st.sidebar.checkbox("▶️ Start Camera")
show_boxes = st.sidebar.checkbox("📦 Show Bounding Boxes", value=True)
camera_index = st.sidebar.number_input("Select Camera Index", min_value=0, max_value=5, value=0, step=1)

FRAME_WINDOW = st.image([])
st.sidebar.markdown("---")
prob_chart = st.sidebar.empty()

# ----------------- FER INITIALIZATION -----------------
cap = cv2.VideoCapture(camera_index)
detector = FER(mtcnn=True)

# ----------------- MAIN LOOP -----------------
if run:
    while True:
        ret, frame = cap.read()
        if not ret:
            st.error("⚠️ Cannot access camera.")
            break

        # analyze emotions
        results = detector.detect_emotions(frame)

        if results:
            for face in results:
                (x, y, w, h) = face["box"]

                # get dominant emotion
                emotion, score = max(face["emotions"].items(), key=lambda item: item[1])

                if show_boxes:
                    cv2.putText(frame, f"{emotion} ({score:.2f})", (x, y - 10),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

                # show probability chart
                emotions = face["emotions"]
                df = pd.DataFrame(emotions.items(), columns=["Emotion", "Score"])
                prob_chart.bar_chart(df.set_index("Emotion"))

        # Convert BGR → RGB
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        FRAME_WINDOW.image(frame)

cap.release()
