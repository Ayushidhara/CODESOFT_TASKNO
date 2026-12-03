"""Capture face crops into one labeled training folder using a webcam."""

from __future__ import annotations

import argparse
from pathlib import Path

import cv2

from face_utils import FACE_SIZE, detect_faces, load_face_detector, safe_subject_name

DATA_DIR = Path(__file__).parent / "data" / "faces"


def main() -> None:
    parser = argparse.ArgumentParser(description="Capture labeled face samples from a webcam.")
    parser.add_argument("--name", required=True, help="Consenting subject's label")
    parser.add_argument("--count", type=int, default=30, help="Number of samples to save")
    parser.add_argument("--camera", type=int, default=0, help="Camera index (default: 0)")
    args = parser.parse_args()
    if args.count < 1:
        parser.error("--count must be at least 1")

    subject = safe_subject_name(args.name)
    output_dir = DATA_DIR / subject
    output_dir.mkdir(parents=True, exist_ok=True)
    detector = load_face_detector()
    camera = cv2.VideoCapture(args.camera)
    if not camera.isOpened():
        raise RuntimeError(f"Could not open camera index {args.camera}.")

    saved = 0
    try:
        print("Center one face in the frame. Press q to stop early.")
        while saved < args.count:
            ok, frame = camera.read()
            if not ok:
                raise RuntimeError("Could not read a frame from the camera.")
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            boxes = detect_faces(gray, detector)
            for x, y, width, height in boxes:
                cv2.rectangle(frame, (x, y), (x + width, y + height), (0, 255, 0), 2)
            cv2.putText(frame, f"Saved: {saved}/{args.count} | q: quit",
                        (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 0), 2)
            cv2.imshow("Face enrollment", frame)
            key = cv2.waitKey(1) & 0xFF
            if key == ord("q"):
                break
            if len(boxes) > 0 and key == ord(" "):
                x, y, width, height = max(boxes, key=lambda box: box[2] * box[3])
                crop = cv2.resize(gray[y:y + height, x:x + width], FACE_SIZE)
                saved += 1
                file_path = output_dir / f"{subject}_{saved:03d}.png"
                if not cv2.imwrite(str(file_path), crop):
                    raise OSError(f"Could not save face image: {file_path}")
                print(f"Saved {file_path}")
    finally:
        camera.release()
        cv2.destroyAllWindows()
    print(f"Captured {saved} face sample(s) for {subject}.")


if __name__ == "__main__":
    main()
