# Movis ArUco / AprilTag Markers

A Python computer vision project for generating, detecting, and localizing `tag36h11` AprilTag fiducial markers in real time using OpenCV and `pupil-apriltags`.

## Features

- **Marker Generation**: Generates printable 800×800 px `tag36h11` markers (IDs `0`–`4`) via OpenCV's `cv2.aruco` module.
- **Real-Time Detection & 6-DoF Pose Estimation**: Detects `tag36h11` markers from a live camera stream, outlines tag boundaries and centers, and overlays tag ID, 3D translation (`x`, `y`, `z` in meters), and Euler angles (`yaw`, `pitch`, `roll` in degrees).
- **Distance & Localization**: Computes and displays the Euclidean distance (`dist` in meters) from the camera to each detected marker, with automatic fallback from camera index `1` to `0`.
- **Camera Diagnostics**: Includes utility scripts to scan camera indices and test live capture before running detection.

## Project Structure

```text
Movis_ArUco_Markers/
├── Detection/
│   ├── detection.py          # Real-time AprilTag detection with 3D pose & orientation overlay
│   └── detection1.py         # Commented/structured detection script targeting camera index 1
├── Localization/
│   └── localization.py       # Real-time detection with 3D pose, orientation, and distance (m)
├── Markers/
│   ├── generate_apriltags.py # Generates 800x800 px tag36h11 markers (IDs 0–4)
│   └── generated/            # Pre-generated PNG markers (tag36h11_id_0.png .. tag36h11_id_4.png)
├── Tests/
│   ├── camera_test.py        # Probes camera indices 0–5 and prints working resolutions
│   └── test_camera_1.py      # Tests frame capture from camera index 1
├── commands.txt              # Quick environment setup commands (Windows PowerShell)
├── requirements.txt          # Pinned Python dependencies
└── .gitignore
```

## Requirements

- Python 3.11+ (tested with Python 3.11.9)
- Webcam or connected phone/external camera
- Python packages (listed in `requirements.txt`):
  - `opencv-python==4.10.0.84`
  - `numpy==1.26.4`
  - `pupil-apriltags==1.0.4.post11`

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/harins3107/ArUco_Markers.git
   cd ArUco_Markers
   ```

2. **Create and activate a virtual environment**

   Windows (PowerShell):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   macOS / Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 1. Check Available Cameras

Scan camera indices `0` through `5` to identify which index corresponds to your webcam or phone camera:

```bash
python Tests/camera_test.py
```

To test capture specifically on camera index `1` (press `q` to quit):

```bash
python Tests/test_camera_1.py
```

### 2. Generate AprilTag Markers

Generate 5 `tag36h11` markers (IDs `0`–`4`) into `Markers/generated/`:

```bash
python Markers/generate_apriltags.py
```

Print the generated PNGs from `Markers/generated/` and measure the printed black-square side length in meters for accurate pose estimation.

### 3. Run Real-Time Marker Detection

Run either detection script to view live tag boundaries, IDs, 3D coordinates (`x`, `y`, `z`), and orientation (`yaw`, `pitch`, `roll`):

```bash
python Detection/detection.py
```

or the step-by-step commented version:

```bash
python Detection/detection1.py
```

Press `Esc` (or close the window in `detection.py`) to exit.

### 4. Run Real-Time Localization

Run the localization script to additionally compute and display the Euclidean distance (`dist` in meters) to each detected tag:

```bash
python Localization/localization.py
```

Press `Esc` or close the window to exit.

## Configuration & Calibration Notes

- **Physical Tag Size (`tag_size`)**: Currently set to `0.05` meters (5 cm) in `Detection/detection.py`, `Detection/detection1.py`, and `Localization/localization.py`. Update `tag_size` to match the actual physical width of your printed tag for accurate scale and distance readings.
- **Camera Index**: The scripts default to camera index `1` (e.g., an external or phone camera). `Localization/localization.py` automatically falls back to index `0` if index `1` is unavailable. For `Detection/detection.py` and `Detection/detection1.py`, change `cv2.VideoCapture(1)` to `cv2.VideoCapture(0)` if you are using a built-in laptop webcam.
- **Camera Intrinsics**: Pose estimation currently uses approximate camera intrinsics (`fx = fy = width`, `cx = width / 2`, `cy = height / 2`). Replacing these with calibrated intrinsic parameters from camera calibration will significantly improve 3D position, orientation, and distance accuracy.
