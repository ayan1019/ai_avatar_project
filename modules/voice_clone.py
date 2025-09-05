import os
import logging
import torch
import inspect
import pkgutil
import importlib
import TTS  # root package
from TTS.api import TTS as CoquiTTS

logging.basicConfig(level=logging.INFO, force=True)

# --- Auto allowlist all classes inside TTS.* modules ---
def allowlist_all_tts_classes():
    safe_classes = []
    for _, module_name, _ in pkgutil.walk_packages(TTS.__path__, TTS.__name__ + "."):
        try:
            module = importlib.import_module(module_name)
            for _, obj in inspect.getmembers(module, inspect.isclass):
                # Avoid stdlib/torch classes, only keep TTS-related
                if obj.__module__.startswith("TTS"):
                    safe_classes.append(obj)
        except Exception:
            continue

    if safe_classes:
        torch.serialization.add_safe_globals(safe_classes)
        logging.info(f"Allowlisted {len(safe_classes)} TTS classes")

allowlist_all_tts_classes()
# -------------------------------------------------------

def clone_voice(audio_path: str, output_dir="outputs") -> str:
    try:
        os.makedirs(output_dir, exist_ok=True)
        cloned_audio_path = os.path.join(output_dir, "cloned_voice.wav")

        logging.info(f"Cloning voice using reference audio {audio_path}")

        # Load XTTS model
        tts = CoquiTTS("tts_models/multilingual/multi-dataset/xtts_v2")

        # Generate cloned voice
        tts.tts_to_file(
            text="Hello! This is your cloned voice speaking.",
            speaker_wav=audio_path,
            file_path=cloned_audio_path,
            language="en",
        )

        logging.info(f"Cloned voice saved at {cloned_audio_path}")
        return cloned_audio_path

    except Exception as e:
        logging.exception("Voice cloning failed")
        raise
