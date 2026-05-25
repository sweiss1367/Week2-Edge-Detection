"""
Week 2 Assignment: Real-Time Edge Detection and Morphological Filtering
Uses OpenCV and NumPy to process a video file frame by frame.

HOW TO RUN:
    Place IMG_3238.MOV in the same folder as this script, then run:
        python edge_detection.py

NOTE: To use a webcam instead of the video file, change this line:
    video_path = "IMG_3238.MOV"
to:
    video_path = 0
where 0 is the index of the default webcam.
"""

import os
import cv2
import numpy as np

# =============================================================================
# STEP 1: Open the video file
# =============================================================================
# Build the full path to the video file using the script's own folder location.
# This means IMG_3238.MOV must be placed in the same folder as edge_detection.py.
# Using os.path ensures the script finds the video correctly no matter which
# directory your terminal is in when you run it.
# To use a live webcam instead, replace the two lines below with: video_path = 0
script_dir = os.path.dirname(os.path.abspath(__file__))
video_path = os.path.join(script_dir, "IMG_3238.MOV")
cap = cv2.VideoCapture(video_path)

# Check that the file was found and opened successfully.
# If not, print a helpful message and stop the program.
if not cap.isOpened():
    print("ERROR: Could not open the video file.")
    print(f"File expected: {video_path}")
    print("Make sure IMG_3238.MOV is in the same folder as edge_detection.py.")
    print("Tip: To use your webcam instead, set video_path = 0 above.")
    exit()

print("Video file opened successfully. Press 'q' to quit.")

# =============================================================================
# STEP 2: Set a maximum display width to keep windows fitting on screen
# =============================================================================
# iPhone videos are often 1080p or 4K and can overflow a laptop monitor.
# Frames wider than this value will be scaled down proportionally for display.
# Raise this number if the video looks too small; lower it if too large.
MAX_DISPLAY_WIDTH = 720

# =============================================================================
# STEP 3: Define the morphological kernel
# =============================================================================
# A kernel is a small matrix used by dilation and erosion to examine the
# pixels surrounding each point in the image.
# A 5x5 matrix of ones is the standard size for this assignment.
kernel = np.ones((5, 5), np.uint8)

# =============================================================================
# STEP 4: Process each frame in a loop
# =============================================================================
while True:
    # Read the next frame from the video.
    # ret   — True if a frame was successfully read; False at end of video.
    # frame — the image data for this frame (color, in BGR format).
    ret, frame = cap.read()

    # If ret is False, the video has ended — exit the loop.
    if not ret:
        print("End of video reached.")
        break

    # -------------------------------------------------------------------------
    # Resize for display if the frame is wider than MAX_DISPLAY_WIDTH.
    # This only affects what is shown on screen — not the processing itself.
    # -------------------------------------------------------------------------
    height, width = frame.shape[:2]
    if width > MAX_DISPLAY_WIDTH:
        scale      = MAX_DISPLAY_WIDTH / width
        new_width  = MAX_DISPLAY_WIDTH
        new_height = int(height * scale)
        frame      = cv2.resize(frame, (new_width, new_height))

    # -------------------------------------------------------------------------
    # STEP 5: Convert the frame to grayscale
    # -------------------------------------------------------------------------
    # Canny edge detection requires a single-channel (grayscale) image.
    # cv2.COLOR_BGR2GRAY converts the 3-channel color frame to 1 channel.
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # -------------------------------------------------------------------------
    # STEP 6: Apply Canny edge detection
    # -------------------------------------------------------------------------
    # Canny finds boundaries where pixel brightness changes sharply.
    #   100 — lower threshold: gradients below this value are treated as noise.
    #   200 — upper threshold: gradients above this are definite edges.
    #   Gradients between 100–200 are kept only if touching a strong edge.
    edges = cv2.Canny(gray_frame, 100, 200)

    # -------------------------------------------------------------------------
    # STEP 7: Apply dilation to the Canny edge output
    # -------------------------------------------------------------------------
    # Dilation expands (grows) every white edge pixel outward by the kernel size.
    # Result: edges become thicker and small gaps between segments are filled in.
    dilated_edges = cv2.dilate(edges, kernel, iterations=1)

    # -------------------------------------------------------------------------
    # STEP 8: Apply erosion to the dilated edge output
    # -------------------------------------------------------------------------
    # Erosion shrinks (contracts) white pixels inward by the kernel size.
    # We erode the DILATED edges (not the raw Canny edges) because Canny
    # produces lines that are only 1 pixel wide — eroding those directly
    # removes them entirely and produces a blank window. Eroding the dilated
    # edges (which are several pixels thick) gives a visible, meaningful result:
    # edges are thinned back down and fine noise details are removed.
    eroded_edges = cv2.erode(dilated_edges, kernel, iterations=1)

    # -------------------------------------------------------------------------
    # STEP 9: Display all four windows
    # -------------------------------------------------------------------------
    cv2.imshow("Original Frame", frame)            # Full color video frame
    cv2.imshow("Edges", edges)                     # Raw Canny edge output
    cv2.imshow("Dilated Edges", dilated_edges)     # Edges expanded by dilation
    cv2.imshow("Eroded Edges", eroded_edges)       # Dilated edges thinned by erosion

    # -------------------------------------------------------------------------
    # STEP 10: Wait for a key press — exit cleanly when q is pressed
    # -------------------------------------------------------------------------
    # waitKey(1) pauses for 1 ms per frame to keep playback near real-time speed.
    # The & 0xFF mask ensures the key code is read correctly on all platforms.
    if cv2.waitKey(1) & 0xFF == ord("q"):
        print("Quit key pressed. Exiting.")
        break

# =============================================================================
# STEP 11: Release resources and close all windows
# =============================================================================
# Always release the video capture and destroy windows to free system memory.
cap.release()
cv2.destroyAllWindows()
