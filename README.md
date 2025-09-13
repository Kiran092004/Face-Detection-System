# 🎭 Real-Time Emotion Detection App  

This project is a **real-time facial emotion detection web app** built using **Streamlit**, **OpenCV**, and the **FER (Facial Emotion Recognition)** deep learning library.  
It uses your webcam to capture live video, detects faces, and predicts human emotions such as *happy, sad, angry, surprised, disgust, fear, neutral*, and more.  

---

## 🚀 Features  
- 📸 **Live Webcam Feed** – Stream real-time video from your camera.  
- 😀 **Emotion Recognition** – Detect multiple emotions per face using AI.  
- 📦 **Bounding Boxes** – Draw boxes around detected faces with emotion labels.  
- 📊 **Emotion Probability Chart** – Visualize confidence scores of all emotions.  
- ⚙️ **Custom Controls** – Start/stop camera, switch camera index, and toggle bounding boxes.  

---

## 🛠️ Tech Stack  
- **Python 3.x**  
- **Streamlit** – For the interactive web interface  
- **OpenCV** – For video processing  
- **FER (Facial Emotion Recognition)** – Pre-trained deep learning model for emotion detection  
- **NumPy & Pandas** – For data handling and chart plotting  

---

## 📂 Project Structure  
emotion-detection-app/
│
├── app.py # Main Streamlit application
├── requirements.txt # Python dependencies
└── README.md # Project documentation


---

## ▶️ Installation & Usage  

### 1. Clone the Repository  
```bash
git clone https://github.com/your-username/emotion-detection-app.git
cd emotion-detection-app


2. Install Dependencies
Make sure you have Python 3.8+ installed. Then run:

pip install -r requirements.txt


3. Run the Application
streamlit run app.py    


4. Open in Browser
Go to http://localhost:8501
 to use the app 🎉