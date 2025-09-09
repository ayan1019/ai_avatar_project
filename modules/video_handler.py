import moviepy.editor as mp
import os
import cv2
import logging
import traceback

def extract_audio_from_video(video_path: str, output_dir="outputs") -> str:
    try:
        os.makedirs(output_dir, exist_ok=True)
        audio_path = os.path.join(output_dir, "extracted_audio.wav")  # define properly

        logging.info(f"Extracting audio from {video_path}")
        video = mp.VideoFileClip(video_path)

        if not video.audio:
            raise ValueError("No audio track found in the video.")

        video.audio.write_audiofile(audio_path)
        logging.info(f"Audio saved at {audio_path}")

        return audio_path

    except Exception as e:
        tb = traceback.format_exc()
        error_message = f"❌ Error occurred in extract_audio_from_video: {e}\n{tb}"
        logging.error(error_message)
        return None


def extract_face(video_path: str, output_path="outputs/face.jpg") -> str:
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True) 

        cap = cv2.VideoCapture(video_path)
        ret, frame = cap.read()
        cap.release()

        if not ret:
            raise ValueError("Failed to read frame from video")

        cv2.imwrite(output_path, frame)
        logging.info(f"Face frame saved at {output_path}")
        return output_path

    except Exception as e:
        tb = traceback.format_exc()
        error_message = f"❌ Error occurred in extract_face: {e}\n{tb}"
        logging.error(error_message)
        return None
