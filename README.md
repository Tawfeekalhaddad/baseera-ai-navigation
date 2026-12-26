# Baseera – AI Indoor Navigation System

An indoor navigation architecture designed to assist visually impaired users by combining **YOLO** obstacle detection, **OCR** signage reading, **Visual SLAM** spatial tracking, **BLE Beacons**, and **Vision-Language** guidance.

## Architecture Pipeline
`Camera Feed -> YOLO + OCR -> Visual SLAM + BLE Fusion -> Vision-Language Advisor -> Audio Guidance`

## Run Locally
```bash
python -m src.main
python -m unittest discover -s tests
```
