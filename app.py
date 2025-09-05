import streamlit as st
import logging
from modules.video_handler import extract_audio_from_video, extract_face_frame
from modules.voice_clone import clone_voice
from modules.avatar_generator import generate_avatar
from modules.utils import save_uploaded_file

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.FileHandler("app.log"), logging.StreamHandler()]
)

st.title("🧑‍💻 AI Talking Avatar Generator")

uploaded_file = st.file_uploader("Upload a video file", type=["mp4", "mov", "avi"])

if uploaded_file:
    try:
        st.success("Video uploaded successfully!")
        video_path = save_uploaded_file(uploaded_file, "uploads")

        # Step 1: Extract audio
        st.info("Extracting audio...")
        audio_path = extract_audio_from_video(video_path)

        # Step 2: Clone voice
        st.info("Cloning user’s voice...")
        cloned_audio_path = clone_voice(audio_path)

        # Step 3: Extract face
        st.info("Extracting face frame...")
        face_path = extract_face_frame(video_path)

        # Step 4: Generate avatar
        st.info("Generating talking avatar (Wave2Lip)...")
        avatar_path = generate_avatar(face_path, cloned_audio_path)

        st.video(avatar_path)
        st.success("✅ Avatar generated successfully!")

    

    except Exception as e:
        logging.exception(f"Failed to extract audio: {e}")
        # st.error(f"❌ Error: {e}")

    import traceback
    _traceback = traceback.format_exc()
    print (_traceback)
    logging.exception(_traceback)