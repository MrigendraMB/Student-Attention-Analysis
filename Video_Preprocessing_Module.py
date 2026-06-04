"""Video preprocessing module for attention analysis pipeline.

Author: Mrigendra Man Baidhya
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Dict, Iterator, List, Optional, Tuple

import cv2
import numpy as np


AUTHOR = "Mrigendra Man Baidhya"


@dataclass
class VideoMetadata:
    """Container for video metadata used by backend services."""

    path: str
    fps: float
    total_frames: int
    width: int
    height: int
    duration_seconds: float
    frame_interval: int
    target_fps: int

    def as_dict(self) -> Dict[str, float | int | str]:
        return {
            "path": self.path,
            "fps": self.fps,
            "total_frames": self.total_frames,
            "width": self.width,
            "height": self.height,
            "duration_seconds": self.duration_seconds,
            "frame_interval": self.frame_interval,
            "target_fps": self.target_fps,
        }


class VideoPreprocessingModule:
    """Production-ready video preprocessing for backend integration.

    Default behavior matches the core processing pipeline by sampling at 4 FPS.
    """

    def __init__(self, target_fps: int = 4, resize: Optional[Tuple[int, int]] = None):
        self.target_fps = target_fps
        self.resize = resize

    @staticmethod
    def _open_capture(video_path: str) -> cv2.VideoCapture:
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            raise RuntimeError(f"Unable to open video: {video_path}")
        return cap

    def validate_video(self, video_path: str) -> Tuple[bool, str]:
        """Validate that a video file exists and can be decoded."""
        if not video_path:
            return False, "Video path is empty."
        if not os.path.exists(video_path):
            return False, f"Video file does not exist: {video_path}"

        cap = cv2.VideoCapture(video_path)
        try:
            if not cap.isOpened():
                return False, f"OpenCV could not open: {video_path}"

            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            fps = float(cap.get(cv2.CAP_PROP_FPS) or 0.0)
            if total_frames <= 0:
                return False, "Video has no decodable frames."
            if fps <= 0:
                return False, "Video FPS metadata is invalid."

            ok, _ = cap.read()
            if not ok:
                return False, "Video cannot be decoded frame-by-frame."

            return True, "Video validation passed."
        finally:
            cap.release()

    def get_video_metadata(self, video_path: str) -> VideoMetadata:
        """Return video properties required by downstream processing."""
        valid, message = self.validate_video(video_path)
        if not valid:
            raise ValueError(message)

        cap = self._open_capture(video_path)
        try:
            fps = float(cap.get(cv2.CAP_PROP_FPS))
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            duration_seconds = total_frames / fps if fps > 0 else 0.0
            frame_interval = self.calculate_frame_interval(fps)

            return VideoMetadata(
                path=video_path,
                fps=round(fps, 3),
                total_frames=total_frames,
                width=width,
                height=height,
                duration_seconds=round(duration_seconds, 3),
                frame_interval=frame_interval,
                target_fps=self.target_fps,
            )
        finally:
            cap.release()

    def calculate_frame_interval(self, source_fps: float) -> int:
        """Compute frame skip interval to match the configured target FPS."""
        return max(int(round(source_fps / float(self.target_fps))), 1)

    def iter_sampled_frames(
        self,
        video_path: str,
        convert_to_rgb: bool = True,
        max_frames: Optional[int] = None,
    ) -> Iterator[Tuple[int, np.ndarray]]:
        """Yield sampled frames as (source_frame_index, frame_array)."""
        meta = self.get_video_metadata(video_path)
        cap = self._open_capture(video_path)
        yielded = 0

        try:
            frame_index = 0
            while cap.isOpened():
                success, frame = cap.read()
                if not success:
                    break

                frame_index += 1
                if frame_index % meta.frame_interval != 0:
                    continue

                if self.resize:
                    frame = cv2.resize(frame, self.resize)

                if convert_to_rgb:
                    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

                yielded += 1
                yield frame_index, frame

                if max_frames is not None and yielded >= max_frames:
                    break
        finally:
            cap.release()

    def extract_frames(
        self,
        video_path: str,
        convert_to_rgb: bool = True,
        max_frames: Optional[int] = None,
    ) -> List[np.ndarray]:
        """Extract sampled frames for backend jobs that require in-memory frames."""
        frames: List[np.ndarray] = []
        for _, frame in self.iter_sampled_frames(
            video_path=video_path,
            convert_to_rgb=convert_to_rgb,
            max_frames=max_frames,
        ):
            frames.append(frame)
        return frames


def _print_module_banner() -> None:
    print("=" * 72)
    print(f"Video Preprocessing Module | Author: {AUTHOR}")
    print("4 FPS sampling pipeline-ready module initialized.")
    print("=" * 72)


if __name__ == "__main__":
    _print_module_banner()
    demo_path = "sample_classroom_video.mp4"
    module = VideoPreprocessingModule(target_fps=4)

    ok, msg = module.validate_video(demo_path)
    print(f"Validation: {msg}")
    if ok:
        metadata = module.get_video_metadata(demo_path)
        print("Metadata:", metadata.as_dict())
        extracted = module.extract_frames(demo_path, convert_to_rgb=True, max_frames=5)
        print(f"Sampled frames extracted (max 5 for demo): {len(extracted)}")
