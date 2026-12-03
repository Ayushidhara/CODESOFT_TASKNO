"""Draw Haar Cascade face detections on one input image."""

from __future__ import annotations

import argparse
from pathlib import Path

import cv2

from face_utils import detect_faces, load_face_detector


def main() -> None:
    parser = argparse.ArgumentParser(description="Detect faces in a still image.")
    parser.add_argument("image", type=Path)
    parser.add_argument("--output", type=Path, help="Output image path (default: <name>_detected.png)")
    args = parser.parse_args()
    if not args.image.is_file():
        raise FileNotFoundError(f"Image file does not exist: {args.image}")
    image = cv2.imread(str(args.image))
    if image is None:
        raise ValueError(f"OpenCV could not read image: {args.image}")

    detector = load_face_detector()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    boxes = detect_faces(gray, detector)
    for x, y, width, height in boxes:
        cv2.rectangle(image, (x, y), (x + width, y + height), (0, 255, 0), 2)
    output = args.output or args.image.with_name(f"{args.image.stem}_detected.png")
    if not cv2.imwrite(str(output), image):
        raise OSError(f"Could not write output image: {output}")
    print(f"Detected {len(boxes)} face(s). Result saved to {output}")


if __name__ == "__main__":
    main()
