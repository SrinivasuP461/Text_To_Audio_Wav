import webview
import threading
import os
import sys
import pyttsx3

def resource_path(relative_path):
    """
    Get absolute path to resource, works for dev and for PyInstaller bundle.
    """
    try:
        base_path = sys._MEIPASS  # PyInstaller temp folder
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def save_audio(text, filename, speed, gender):
    if not filename.lower().endswith('.wav'):
        filename += '.wav'

    # Create a new pyttsx3 engine instance each time
    engine = pyttsx3.init()

    # Select voice by gender
    voices = engine.getProperty('voices')
    voice_id = None
    gender_preference = gender.lower()

    for voice in voices:
        name = voice.name.lower()
        vid = voice.id.lower()
        if gender_preference == 'female':
            if 'female' in name or 'zira' in name or 'zira' in vid:
                voice_id = voice.id
                break
        elif gender_preference == 'male':
            if 'male' in name or 'david' in name or 'mark' in name or 'male' in vid:
                voice_id = voice.id
                break

    if voice_id:
        engine.setProperty('voice', voice_id)

    engine.setProperty('rate', speed)
    engine.save_to_file(text, filename)
    engine.runAndWait()
    engine.stop()

class Api:
    def text_to_audio(self, text, filename, speed, voice):
        thread = threading.Thread(target=save_audio, args=(text, filename, speed, voice), daemon=True)
        thread.start()
        thread.join()
        full_path = os.path.abspath(filename if filename.lower().endswith('.wav') else filename + '.wav')
        return f"Audio saved as {full_path}"

if __name__ == '__main__':
    gui_path = resource_path("gui.html")
    api = Api()
    webview.create_window("Offline Text to Audio", gui_path, js_api=api,  maximized=True)
    webview.start()
