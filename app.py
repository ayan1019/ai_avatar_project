import streamlit as st
import logging
import traceback
from modules.video_handler import extract_audio_from_video, extract_face
from modules.voice_clone import clone_voice
from modules.avatar_generator import generate_avatar
from modules.utils import save_uploaded_file

# ----------------- Logging Setup -----------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("app.log", mode="w"),  # overwrite on each run
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
# -------------------------------------------------

st.title("🧑‍💻 AI Talking Avatar Generator")

uploaded_file = st.file_uploader("Upload a video file", type=["mp4", "mov", "avi"])

if uploaded_file:
    try:
        st.success("📂 Video uploaded successfully!")
        video_path = save_uploaded_file(uploaded_file, "uploads")
        logger.info(f"Uploaded video saved at {video_path}")

        # Step 1: Extract audio
        st.info("🎵 Extracting audio...")
        logger.info("Starting audio extraction...")
        audio_path = extract_audio_from_video(video_path)
        logger.info(f"Audio extracted: {audio_path}")

        # Step 2: Clone voice
        st.info("🗣️ Cloning user’s voice...")
        logger.info("Starting voice cloning...")
        cloned_audio_path = clone_voice(audio_path)
        logger.info(f"Cloned voice saved at {cloned_audio_path}")

        # Step 3: Extract face
        st.info("🖼️ Extracting face frame...")
        logger.info("Starting face extraction...")
        face_path = extract_face(video_path)
        logger.info(f"Face frame saved at {face_path}")

        # Step 4: Generate avatar
        st.info("🤖 Generating talking avatar (this may take a while)...")
        logger.info("Running SadTalker inference...")
        avatar_path = generate_avatar(face_path, cloned_audio_path)
        logger.info(f"Avatar video generated: {avatar_path}")

        st.video(avatar_path)
        st.success("✅ Avatar generated successfully!")

    except Exception as e:
        tb = traceback.format_exc()
        error_message = f"❌ Error occurred: {e}\n{tb}"
        logger.error(error_message)
        st.error("❌ Something went wrong while generating your avatar. Please check `app.log` for details.")
