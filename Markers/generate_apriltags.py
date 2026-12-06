import cv2
from pathlib import Path

# AprilTag dictionary
dictionary = cv2.aruco.getPredefinedDictionary(
    cv2.aruco.DICT_APRILTAG_36h11
)

# Folder where generated markers will be saved
output_folder = Path(__file__).parent / "generated"
output_folder.mkdir(parents=True, exist_ok=True)

# Generate 5 markers: IDs 0, 1, 2, 3, 4
for marker_id in range(5):

    # Size of generated image in pixels
    marker_image = cv2.aruco.generateImageMarker(
        dictionary,
        marker_id,
        800
    )

    # Save the marker
    output_path = output_folder / f"tag36h11_id_{marker_id}.png"

    cv2.imwrite(str(output_path), marker_image)

    print(f"Saved: {output_path}")

print("\nDone! Generated 5 AprilTag 36h11 markers.")