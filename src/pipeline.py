"""Core modular pipeline for Baseera AI Indoor Navigation."""

from dataclasses import dataclass
from typing import Dict, List, Tuple


@dataclass
class Detection:
    label: str
    confidence: float
    bbox: Tuple[int, int, int, int]
    distance_m: float


class YOLODetector:
    """Simulates real-time indoor obstacle and doorway detection."""

    def detect(self, frame_meta: Dict) -> List[Detection]:
        return [
            Detection(
                label=item["label"],
                confidence=float(item["confidence"]),
                bbox=tuple(item["bbox"]),
                distance_m=float(item["distance_m"]),
            )
            for item in frame_meta.get("objects", [])
            if item.get("confidence", 0.0) >= 0.45
        ]


class OCREngine:
    """Extracts indoor room and directional signage text."""

    def read_signs(self, frame_meta: Dict) -> List[str]:
        return [s.strip() for s in frame_meta.get("signs", []) if s.strip()]


class BLELocalizer:
    """Estimates closest indoor zone from BLE beacon RSSI readings."""

    def nearest_zone(self, rssi_map: Dict[str, int]) -> str:
        if not rssi_map:
            return "unknown-zone"
        return max(rssi_map.items(), key=lambda kv: kv[1])[0]


class VisualSLAMTracker:
    """Fuses odometry pose updates with BLE zone anchors."""

    def __init__(self) -> None:
        self.ble = BLELocalizer()

    def estimate_pose(self, odom_xy: Tuple[float, float], rssi_map: Dict[str, int]) -> Dict:
        return {
            "x": round(odom_xy[0], 2),
            "y": round(odom_xy[1], 2),
            "zone": self.ble.nearest_zone(rssi_map),
        }


class BaseeraNavigator:
    """Orchestrates detection, OCR, SLAM localization, and spoken guidance."""

    def __init__(self) -> None:
        self.yolo = YOLODetector()
        self.ocr = OCREngine()
        self.slam = VisualSLAMTracker()

    def process_step(
        self,
        frame_meta: Dict,
        odom_xy: Tuple[float, float],
        rssi_map: Dict[str, int],
    ) -> Dict:
        detections = self.yolo.detect(frame_meta)
        signs = self.ocr.read_signs(frame_meta)
        pose = self.slam.estimate_pose(odom_xy, rssi_map)

        warnings = [
            f"Caution: {d.label} {d.distance_m:.1f}m ahead"
            for d in detections
            if d.distance_m <= 2.0
        ]
        sign_note = f"Nearby sign: {', '.join(signs)}." if signs else "No signs detected."
        guidance = " ".join(warnings) if warnings else "Path clear ahead."

        return {
            "pose": pose,
            "detections_count": len(detections),
            "signs": signs,
            "guidance": f"[{pose['zone']}] {guidance} {sign_note}".strip(),
        }
