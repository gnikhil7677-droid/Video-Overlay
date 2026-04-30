"""
Task 0: Run any video with random text at any place in the video,
and a text ribbon at the bottom: "python assignment, version 0"
displayed continuously.
Uses OpenCV to add overlays on a video (or generate a demo video).
"""

import cv2
import numpy as np
import random
import time

def generate_demo_video(output_path="task0_output.mp4", duration_sec=10, fps=30):
    """
    Generates a demo video (colored noise background) with:
    - Random text at random positions (refreshes every second)
    - A continuous bottom ribbon: 'python assignment, version 0'
    """
    width, height = 1280, 720
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    total_frames = duration_sec * fps
    ribbon_height = 50  # pixels for bottom ribbon

    random_texts = [
        "Automotive Intelligence 2026",
        "MTech Assignment",
        "OpenCV Python Demo",
        "Signal Processing",
        "Frame Analysis Active",
        "Nikhil - PRN: 25070152014",
        "Jan-April 2026 Semester",
    ]

    current_text = random.choice(random_texts)
    current_text_pos = (random.randint(50, width - 300), random.randint(50, height - 200))
    last_text_refresh = 0

    for frame_idx in range(total_frames):
        # --- Background: animated color gradient ---
        frame = np.zeros((height, width, 3), dtype=np.uint8)
        t = frame_idx / fps
        r = int(127 + 127 * np.sin(2 * np.pi * t / 5))
        g = int(127 + 127 * np.sin(2 * np.pi * t / 7 + 2))
        b = int(127 + 127 * np.sin(2 * np.pi * t / 3 + 4))
        frame[:] = (b, g, r)  # BGR

        # Add some visual noise for interest
        noise = np.random.randint(-30, 30, frame.shape, dtype=np.int16)
        frame = np.clip(frame.astype(np.int16) + noise, 0, 255).astype(np.uint8)

        # --- Refresh random text every second ---
        if frame_idx - last_text_refresh >= fps:
            current_text = random.choice(random_texts)
            current_text_pos = (
                random.randint(50, width - 400),
                random.randint(80, height - ribbon_height - 50)
            )
            last_text_refresh = frame_idx

        # --- Draw random text at random position ---
        cv2.putText(
            frame,
            current_text,
            current_text_pos,
            cv2.FONT_HERSHEY_SIMPLEX,
            1.0,
            (255, 255, 255),
            2,
            cv2.LINE_AA
        )

        # --- Draw bottom ribbon ---
        ribbon_y = height - ribbon_height
        cv2.rectangle(frame, (0, ribbon_y), (width, height), (20, 20, 20), -1)

        # Scrolling effect for ribbon text
        ribbon_text = "  |  python assignment, version 0  |  python assignment, version 0  |  python assignment, version 0  |  "
        scroll_speed = 3  # pixels per frame
        text_x = width - (frame_idx * scroll_speed) % (width + 1500)

        cv2.putText(
            frame,
            ribbon_text,
            (text_x, height - 15),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.65,
            (0, 255, 255),
            2,
            cv2.LINE_AA
        )

        # Frame counter
        cv2.putText(
            frame,
            f"Frame: {frame_idx:04d}  |  Time: {t:.2f}s",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (200, 200, 200),
            1,
            cv2.LINE_AA
        )

        out.write(frame)

    out.release()
    print(f"[Task 0] Video saved to: {output_path}")
    print(f"[Task 0] Duration: {duration_sec}s | FPS: {fps} | Resolution: {width}x{height}")


def overlay_on_existing_video(input_path, output_path="task0_overlaid.mp4"):
    """
    Overlay random text + ribbon on an existing video file.
    Use this if you have your own video to process.
    """
    cap = cv2.VideoCapture(input_path)
    if not cap.isOpened():
        print(f"[ERROR] Cannot open video: {input_path}")
        return

    fps = cap.get(cv2.CAP_PROP_FPS)
    width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    ribbon_height = 50
    random_texts = [
        "Automotive Intelligence 2026",
        "MTech Assignment - Nikhil",
        "PRN: 25070152014",
        "OpenCV Overlay Active",
    ]

    frame_idx = 0
    current_text = random.choice(random_texts)
    current_text_pos = (random.randint(50, width - 300), 80)
    last_text_refresh = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if frame_idx - last_text_refresh >= fps:
            current_text = random.choice(random_texts)
            current_text_pos = (
                random.randint(50, max(51, width - 400)),
                random.randint(80, max(81, height - ribbon_height - 50))
            )
            last_text_refresh = frame_idx

        # Random text overlay
        cv2.putText(frame, current_text, current_text_pos,
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2, cv2.LINE_AA)

        # Bottom ribbon
        ribbon_y = height - ribbon_height
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, ribbon_y), (width, height), (20, 20, 20), -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)

        scroll_x = width - (frame_idx * 3) % (width + 1500)
        cv2.putText(frame,
                    "  |  python assignment, version 0  " * 4,
                    (scroll_x, height - 15),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 255), 2, cv2.LINE_AA)

        out.write(frame)
        frame_idx += 1

    cap.release()
    out.release()
    print(f"[Task 0] Overlaid video saved: {output_path}")


if __name__ == "__main__":
    print("=" * 60)
    print("TASK 0: Video with Text Overlay + Bottom Ribbon")
    print("=" * 60)

    # Option A: Generate a demo video (no input needed)
    generate_demo_video("task0_output.mp4", duration_sec=15, fps=30)

    # Option B: Uncomment below to overlay on your own video
    # overlay_on_existing_video("your_video.mp4", "task0_overlaid.mp4")

    print("\nTo play the output video:")
    print("  python -c \"import cv2; cap=cv2.VideoCapture('task0_output.mp4'); ...\"")
    print("  OR open 'task0_output.mp4' with any media player.")
