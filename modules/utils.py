import os
import logging
import traceback

def save_uploaded_file(uploaded_file, folder="uploads") -> str:
    try:
        os.makedirs(folder, exist_ok=True)
        file_path = os.path.join(folder, uploaded_file.name)

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        logging.info(f"File saved to {file_path}")
        return file_path

    except Exception as e:
        tb = traceback.format_exc()
        error_message = f"❌ Error occurred: {e}\n{tb}"
        logging.error(error_message)
