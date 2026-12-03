"""Train an OpenCV LBPH recognizer from labeled folders of face images."""

from __future__ import annotations

import json
from pathlib import Path

import cv2
import numpy as np

from face_utils import FACE_SIZE, create_lbph_recognizer

ROOT = Path(__file__).parent
DATA_DIR = ROOT / "data" / "faces"
MODEL_DIR = ROOT / "models"


def main() -> None:
    if not DATA_DIR.is_dir():
        raise FileNotFoundError(
            f"No face dataset found at {DATA_DIR}. Capture samples first; see README.md."
        )

    faces = []
    labels = []
    names = sorted(path.name for path in DATA_DIR.iterdir() if path.is_dir())
    if not names:
        raise ValueError(f"No subject folders found in {DATA_DIR}.")
    label_map = {index: name for index, name in enumerate(names)}

    for label, name in label_map.items():
        subject_dir = DATA_DIR / name
        image_paths = sorted(
            path for path in subject_dir.iterdir()
            if path.is_file() and path.suffix.lower() in {".png", ".jpg", ".jpeg", ".bmp"}
        )
        usable_before = len(faces)
        for image_path in image_paths:
            image = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
            if image is None:
                print(f"Warning: skipping unreadable image {image_path}")
                continue
            faces.append(cv2.resize(image, FACE_SIZE))
            labels.append(label)
        if len(faces) == usable_before:
            print(f"Warning: no usable images in {subject_dir}")

    if not faces:
        raise ValueError(f"No readable face images found under {DATA_DIR}.")

    recognizer = create_lbph_recognizer()
    recognizer.train(faces, np.asarray(labels, dtype=np.int32))
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    model_path = MODEL_DIR / "lbph_faces.yml"
    labels_path = MODEL_DIR / "labels.json"
    recognizer.write(str(model_path))
    labels_path.write_text(json.dumps(label_map, indent=2), encoding="utf-8")
    print(f"Trained on {len(faces)} image(s) for {len(label_map)} subject(s).")
    print(f"Model: {model_path}")
    print(f"Labels: {labels_path}")


if __name__ == "__main__":
    main()
