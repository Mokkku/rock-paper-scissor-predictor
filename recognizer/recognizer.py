import time
from pathlib import Path
import cv2
import mediapipe

BaseOptions = mediapipe.tasks.BaseOptions
GestureRecognizer = mediapipe.tasks.vision.GestureRecognizer
GestureRecognizerOptions = mediapipe.tasks.vision.GestureRecognizerOptions
VisionRunningMode = mediapipe.tasks.vision.RunningMode

model_path = Path(__file__).resolve().parent / "gesture_recognizer.task"

MOVES = {"Closed_Fist": "rock", "Open_Palm": "paper", "Victory": "scissors",}

class Recognizer:
    def __init__(self):
        self.latest = "None"
        self.camera = cv2.VideoCapture(0)
        options = GestureRecognizerOptions(
            base_options=BaseOptions(model_asset_path=str(model_path)),
            running_mode=VisionRunningMode.LIVE_STREAM,
            result_callback=self._on_result,
        )
        self.recognizer = GestureRecognizer.create_from_options(options)

    def _on_result(self, result, output_image, timestamp_ms):
        if result.gestures:
            self.latest = result.gestures[0][0].category_name
        else:
            self.latest = "Unknown"

    def update(self):
        status, frame = self.camera.read()
        if not status:
            return None

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image = mediapipe.Image(image_format=mediapipe.ImageFormat.SRGB, data=rgb)
        self.recognizer.recognize_async(image, time.monotonic_ns() // 1_000_000)

        cv2.putText(frame, MOVES.get(self.latest,"Unknown"), (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
        cv2.imshow("Gesture", frame)
        return self.latest

    def close(self):
        self.recognizer.close()
        self.camera.release()
        cv2.destroyAllWindows()