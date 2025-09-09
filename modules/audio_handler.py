import librosa
import soundfile as sf
import os
import logging
import traceback
def preprocess_audio(audio_path: str, output_dir="outputs") -> str:
    try:
        os.makedirs(output_dir, exist_ok=True)
        cleaned_audio_path = os.path.join(output_dir, "cleaned_audio.wav")

        logging.info(f"Preprocessing audio {audio_path}")
        y, sr = librosa.load(audio_path, sr=16000)
        sf.write(cleaned_audio_path, y, sr)

        logging.info(f"Cleaned audio saved at {cleaned_audio_path}")
        return cleaned_audio_path

    except Exception as e:
        tb = traceback.format_exc()
        error_message = f"❌ Error occurred: {e}\n{tb}"
        logging.error(error_message)
