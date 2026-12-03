"""Shared helpers for Haar face detection and LBPH face recognition."""

from __future__ import annotations

import re
from pathlib import Path

FACE_SIZE = (200, 200)


def safe_subject_name(value: str) -> str:
    """Return a filesystem-safe subject label, rejecting empty/unsafe values."""
    cleaned = re.sub(r"[^A-Za-z0-9_-]+", "_", value.strip()).strip("_")
    if not cleaned or cleaned in {".", ".."}:
        raise ValueError("Subject name must contain at least one letter or number.")
    return cleaned[:64]


def load_face_detector():
    import cv2

    cascade_path = Path(cv2.data.haarcascades) / "haarcascade_frontalface_default.xml"
    detector = cv2.CascadeClassifier(str(cascade_path))
    if detector.empty():
        raise RuntimeError(f"Could not load Haar Cascade: {cascade_path}")
    return detector


def detect_faces(gray_image, detector):
    """Return bounding boxes for faces in a grayscale image."""
    return detector.detectMultiScale(
        gray_image, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40)
    )


def create_lbph_recognizer():
    import cv2

    if not hasattr(cv2, "face"):
        raise RuntimeError(
            "LBPH is unavailable. Install opencv-contrib-python, not opencv-python."
        )
    return cv2.face.LBPHFaceRecognizer_create()
