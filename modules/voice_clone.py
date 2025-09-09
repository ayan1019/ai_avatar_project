import os
import logging
import torch
import inspect
import pkgutil
import importlib
import TTS  # root package
from TTS.api import TTS as CoquiTTS
import traceback

logging.basicConfig(level=logging.INFO, force=True)

# --- Auto allowlist all classes inside TTS.* modules ---
def allowlist_all_tts_classes():
    safe_classes = []
    for _, module_name, _ in pkgutil.walk_packages(TTS.__path__, TTS.__name__ + "."):
        try:
            module = importlib.import_module(module_name)
            for _, obj in inspect.getmembers(module, inspect.isclass):
                if obj.__module__.startswith("TTS"):
                    safe_classes.append(obj)
        except Exception:
            continue

    if safe_classes:
        torch.serialization.add_safe_globals(safe_classes)
        logging.info(f"Allowlisted {len(safe_classes)} TTS classes")

allowlist_all_tts_classes()
# -------------------------------------------------------

def clone_voice(audio_path: str, output_path="outputs/cloned_voice.wav") -> str:
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True) 

        logging.info(f"Cloning voice using reference audio {audio_path}")

        # Load XTTS model
        tts = CoquiTTS("tts_models/multilingual/multi-dataset/xtts_v2")

        # Generate cloned voice
        tts.tts_to_file(
            text="Hello! This is your cloned voice speaking.",
            speaker_wav=audio_path,
            file_path=output_path,
            language="en",
        )

        logging.info(f"Cloned voice saved at {output_path}")
        return output_path

    except Exception as e:
        tb = traceback.format_exc()
        error_message = f"❌ Error occurred in clone_voice: {e}\n{tb}"
        logging.error(error_message)
        return None
