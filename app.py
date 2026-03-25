#!/usr/bin/env python3
"""
Helmet App Generator
Run: python create_app.py
"""
import os
import json

def create_dirs():
    dirs = ['utils', 'components', 'assets/images', 'data', '.streamlit', '.github/workflows']
    for d in dirs:
        os.makedirs(d, exist_ok=True)
        if d in ['utils', 'components']:
            open(f"{d}/__init__.py", "w").write("# Init\n")

def create_file(path, content):
    with open(path, "w") as f:
        f.write(content)
    print(f"✅ Created {path}")

def main():
    create_dirs()
    
    # 1. requirements.txt
    create_file("requirements.txt", """streamlit>=1.28.0
opencv-python>=4.8.0
mediapipe>=0.10.0
numpy>=1.24.0
Pillow>=10.0.0
""")
    
    # 2. config.py (Simplified for you to edit easily)
    create_file("config.py", '''COMPANY_NAME = "Your Helmet Company"
COMPANY_TAGLINE = "Your Tagline Here"

HELMET_IMAGES = {
    "racing": {
        "path": "assets/images/helmet_racing.png",
        "name": "Racing Pro",
        "description": "Professional racing helmet",
        "price": "$299",
        "colors": ["Red", "Black", "White"]
    },
    "urban": {
        "path": "assets/images/helmet_urban.png",
        "name": "Urban Cruiser",
        "description": "City commuting helmet",
        "price": "$149",
        "colors": ["Black", "Silver"]
    }
}

THEME = {
    "primary_color": "#FF6B35",
    "secondary_color": "#004E89",
    "background_dark": "#0A0A0A",
    "text_primary": "#FFFFFF"
}
''')
    
    # 3. Main app.py (Complete working version)
    create_file("app.py", '''import streamlit as st
import cv2
import numpy as np
from PIL import Image
import mediapipe as mp

st.set_page_config(page_title="Helmet Fitting App", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .stApp { background: #0A0A0A; }
    h1 { color: #FF6B35 !important; text-align: center; }
    .stButton>button { 
        background: #FF6B35; 
        color: white; 
        border-radius: 20px;
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.title("🏍️ Smart Helmet Fitting")
st.markdown("### AI-Powered Virtual Try-On")

# Sidebar
with st.sidebar:
    st.header("Select Helmet")
    helmet_type = st.selectbox("Model", ["Racing Pro", "Urban Cruiser"])
    st.info("📸 Use the camera below to try on helmets")

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("#### 📷 Camera")
    camera_image = st.camera_input("Take a photo to try on helmet")
    
    if camera_image:
        # Process image
        bytes_data = camera_image.getvalue()
        nparr = np.frombuffer(bytes_data, np.uint8)
        frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        # Face detection with MediaPipe
        mp_face_detection = mp.solutions.face_detection
        face_detection = mp_face_detection.FaceDetection(min_detection_confidence=0.7)
        
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_detection.process(rgb_frame)
        
        if results.detections:
            # Get face bounding box
            detection = results.detections[0]
            bbox = detection.location_data.relative_bounding_box
            h, w = frame.shape[:2]
            
            x = int(bbox.xmin * w)
            y = int(bbox.ymin * h)
            width = int(bbox.width * w)
            height = int(bbox.height * h)
            
            # Draw rectangle around face
            cv2.rectangle(frame, (x, y), (x+width, y+height), (255, 107, 53), 2)
            
            # Add helmet overlay (simulated with ellipse)
            center_x = x + width//2
            helmet_y = y - height//3
            cv2.ellipse(frame, (center_x, helmet_y), 
                       (width, height//2), 0, 0, 360, (100, 100, 100), -1)
            
            # Display result
            st.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), 
                    caption="Virtual Fitting Result", use_column_width=True)
            
            # Fit analysis
            st.success("✅ Face detected! Helmet overlay applied.")
            
            # Size recommendation
            face_width_cm = width * 0.026  # Approximate conversion
            if face_width_cm < 14:
                size = "S"
            elif face_width_cm < 15:
                size = "M"
            else:
                size = "L"
            
            st.info(f"📏 Recommended Size: **{size}**")
        else:
            st.warning("No face detected. Please try again.")

with col2:
    st.markdown("#### ℹ️ Instructions")
    st.write("""
    1. Allow camera access
    2. Position your face in center
    3. Click camera button
    4. See virtual fitting result
    
    **Tips:**
    - Good lighting helps
    - Face the camera directly
    - Remove glasses if possible
    """)
    
    if camera_image and results.detections:
        st.markdown("#### 📊 Analysis")
        st.metric("Face Width", f"{face_width_cm:.1f} cm")
        st.metric("Confidence", f"{int(detection.score[0]*100)}%")
        
        st.markdown("#### 🎯 Recommendation")
        st.write(f"Based on your measurements, size **{size}** should fit best.")

st.markdown("---")
st.caption("©️ 2024 Helmet Fitting App | Powered by AI")
''')
    
    # 4. Create placeholder helmet images
    import cv2
    for name in ["helmet_racing.png", "helmet_urban.png"]:
        img = np.zeros((400, 400, 4), dtype=np.uint8)
        cv2.circle(img, (200, 200), 150, (200, 200, 200, 255), -1)
        cv2.putText(img, "PLACEHOLDER", (80, 220), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,0,255), 2)
        cv2.imwrite(f"assets/images/{name}", img)
    
    print("\\n🎉 Project created successfully!")
    print("\\nTo run:")
    print("  pip install -r requirements.txt")
    print("  streamlit run app.py")

if __name__ == "__main__":
    main()