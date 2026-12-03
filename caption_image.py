"""Generate a caption for one image using a pretrained BLIP model."""

from __future__ import annotations

import argparse
from pathlib import Path

DEFAULT_MODEL = "Salesforce/blip-image-captioning-base"


def generate_caption(
    image_path: Path, model_name: str = DEFAULT_MODEL, device_name: str = "auto"
) -> str:
    """Load BLIP and return a caption. Model dependencies are imported lazily."""
    import torch
    from PIL import Image
    from transformers import BlipForConditionalGeneration, BlipProcessor

    if not image_path.is_file():
        raise FileNotFoundError(f"Image file does not exist: {image_path}")
    if device_name == "auto":
        device = "cuda" if torch.cuda.is_available() else "cpu"
    else:
        device = device_name
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA was requested, but no CUDA-enabled PyTorch device is available.")

    processor = BlipProcessor.from_pretrained(model_name)
    model = BlipForConditionalGeneration.from_pretrained(model_name).to(device)
    with Image.open(image_path) as source:
        image = source.convert("RGB")
    inputs = processor(images=image, return_tensors="pt").to(device)
    with torch.inference_mode():
        output = model.generate(**inputs, max_new_tokens=40)
    return processor.decode(output[0], skip_special_tokens=True).strip()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate an image caption with a pretrained BLIP model."
    )
    parser.add_argument("image", type=Path, help="Path to a JPG, PNG, or supported image file")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"Hugging Face model (default: {DEFAULT_MODEL})")
    parser.add_argument("--device", choices=("auto", "cpu", "cuda"), default="auto")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    caption = generate_caption(args.image, args.model, args.device)
    print(f"Caption: {caption}")


if __name__ == "__main__":
    main()
