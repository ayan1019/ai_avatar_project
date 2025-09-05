import moviepy.editor as mp
import os
import cv2
import logging

def extract_audio_from_video(video_path: str, output_dir="outputs") -> str:
    try:
        os.makedirs(output_dir, exist_ok=True)
        audio_path = os.path.join(output_dir, "extracted_audio.wav")

        logging.info(f"Extracting audio from {video_path}")
        video = mp.VideoFileClip(video_path)

        if not video.audio:
            raise ValueError("No audio track found in the video.")

        video.audio.write_audiofile(audio_path)
        logging.info(f"Audio saved at {audio_path}")

        return audio_path

    except Exception as e:
        logging.exception(f"Failed to extract audio: {e}")
        raise


def extract_face(video_path: str, output_dir="outputs") -> str:
    os.makedirs(output_dir, exist_ok=True)
    face_path = os.path.join(output_dir, "face.jpg")

    try:
        cap = cv2.VideoCapture(video_path)
        ret, frame = cap.read()
        cap.release()

        if not ret:
            raise ValueError("Failed to read frame from video")

        cv2.imwrite(face_path, frame)
        logging.info(f"Face frame saved at {face_path}")
        return face_path
    except Exception as e:
        logging.exception(f"Failed to extract audio: {e}")
        raise