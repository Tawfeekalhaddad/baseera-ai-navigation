from src.pipeline import BaseeraNavigator


def main() -> None:
    nav = BaseeraNavigator()
    sample_frame = {
        "objects": [
            {"label": "doorway", "confidence": 0.93, "bbox": [120, 40, 340, 420], "distance_m": 2.8},
            {"label": "chair", "confidence": 0.87, "bbox": [410, 210, 520, 400], "distance_m": 1.4},
        ],
        "signs": ["Lab 204", "Exit ->"],
    }
    result = nav.process_step(
        frame_meta=sample_frame,
        odom_xy=(4.25, 1.80),
        rssi_map={"beacon_corridor_north": -58, "beacon_lobby": -74},
    )
    print(result["guidance"])


if __name__ == "__main__":
    main()
