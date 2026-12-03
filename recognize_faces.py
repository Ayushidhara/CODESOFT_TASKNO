"""Recognize enrolled faces in a live webcam stream using LBPH."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2

from face_utils import FACE_SIZE, create_lbph_recognizer, detect_faces, load_face_detector

ROOT = Path(__file__).parent
MODEL_PATH = ROOT / "models" / "lbph_faces.yml"
LABELS_PATH = ROOT / "models" / "labels.json"


def main() -> None:
    parser = argparse.ArgumentParser(description="Recognize faces from a webcam.")
    parser.add_argument("--camera", type=int, default=0)
    parser.add_argument(
        "--threshold", type=float, default=75.0,
        help="Maximum LBPH distance to accept a predicted label (default: 75)",
    )
    args = parser.parse_args()
    if args.threshold <= 0:
        parser.error("--threshold must be positive")
    if not MODEL_PATH.is_file() or not LABELS_PATH.is_file():
        raise FileNotFoundError("Trained model not found. Run train_model.py first.")

    recognizer = create_lbph_recognizer()
    recognizer.read(str(MODEL_PATH))
    labels = {int(key): value for key, value in json.loads(
        LABELS_PATH.read_text(encoding="utf-8")
    ).items()}
    detector = load_face_detector()
    camera = cv2.VideoCapture(args.camera)
    if not camera.isOpened():
        raise RuntimeError(f"Could not open camera index {args.camera}.")

    try:
        print("Showing live predictions. Press q to quit.")
        while True:
            ok, frame = camera.read()
            if not ok:
                raise RuntimeError("Could not read a frame from the camera.")
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            for x, y, width, height in detect_faces(gray, detector):
                face = cv2.resize(gray[y:y + height, x:x + width], FACE_SIZE)
                label_id, confidence = recognizer.predict(face)
                name = labels.get(label_id, "Unknown")
                if confidence > args.threshold:
                    name = "Unknown"
                text = f"{name} ({confidence:.1f})"
                cv2.rectangle(frame, (x, y), (x + width, y + height), (0, 255, 0), 2)
                cv2.putText(frame, text, (x, max(20, y - 10)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 0), 2)
            cv2.imshow("LBPH face recognition", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
