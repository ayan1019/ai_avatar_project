import os
import subprocess
import logging
import traceback

OUTPUT_DIR = "outputs"

def generate_avatar(face_path, cloned_audio):
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)

        result_dir = os.path.abspath(os.path.join(OUTPUT_DIR, "avatar_result"))
        os.makedirs(result_dir, exist_ok=True)

        # Absolute paths
        face_path = os.path.abspath(face_path)
        cloned_audio = os.path.abspath(cloned_audio)

        # ✅ Validate input files exist
        if not os.path.exists(face_path):
            raise FileNotFoundError(f"Face image not found at {face_path}")
        if not os.path.exists(cloned_audio):
            raise FileNotFoundError(f"Cloned audio not found at {cloned_audio}")

        SADTALKER_PY = "/opt/anaconda3/envs/sadtalker/bin/python"

        command = [
            SADTALKER_PY,
            "inference.py",
            "--driven_audio", cloned_audio,
            "--source_image", face_path,
            "--result_dir", result_dir,
        ]

        logging.info("Running SadTalker inference...")
        logging.info(f"Command: {' '.join(command)}")

        subprocess.run(command, cwd="SadTalker", check=True)

        # ✅ Look for generated .mp4 result
        for file in os.listdir(result_dir):
            if file.endswith(".mp4"):
                result_video = os.path.join(result_dir, file)
                logging.info(f"Avatar video saved to {result_video}")
                return result_video

        raise FileNotFoundError("No .mp4 result found in avatar_result directory")

    except Exception as e:
        tb = traceback.format_exc()
        logging.error(f"❌ Error in generate_avatar: {e}\n{tb}")
        return None
