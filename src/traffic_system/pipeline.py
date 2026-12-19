import argparse
from pathlib import Path

import torch
from ultralytics import YOLO


def process_video(video_path: Path) -> None:
    """Detect and track vehicles in a traffic video."""

    if not video_path.is_file():
        raise FileNotFoundError(f"Video not found: {video_path}")

    device = "cuda:0" if torch.cuda.is_available() else "cpu"

    model = YOLO("yolo11n.pt")

    vehicle_names = {
        "car",
        "bus",
        "truck",
        "motorcycle",
        "bicycle",
    }

    vehicle_classes = [
        class_id
        for class_id, name in model.names.items()
        if name in vehicle_names
    ]

    results = model.track(
        source=str(video_path),
        tracker="bytetrack.yaml",
        device=device,
        classes=vehicle_classes,
        conf=0.25,
        imgsz=640,
        stream=True,
        save=True,
        project=str(Path("runs/traffic").resolve()),
        name="tracking",
        verbose=False,
    )

    frame_count = 0

    for result in results:
        frame_count += 1

        if frame_count % 50 == 0:
            print(f"Processed frames: {frame_count}")

    print(f"Total processed frames: {frame_count}")

    if frame_count:
        print(f"Output directory: {result.save_dir}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Smart Traffic Intelligence System"
    )

    parser.add_argument(
        "--source",
        type=Path,
        required=True,
        help="Path to the input traffic video",
    )

    args = parser.parse_args()

    process_video(args.source)


if __name__ == "__main__":
    main()