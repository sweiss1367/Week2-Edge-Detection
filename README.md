# Real-Time Edge Detection and Morphological Filtering

**Week 2 Assignment — Artificial Intelligence in Computer Vision**

---

## Project Overview

This project demonstrates real-time edge detection and morphological filtering applied to a recorded video file. Using Python and OpenCV, the script reads a video frame by frame and applies computer vision techniques to detect and manipulate edges in each frame. Four output windows are displayed simultaneously so the effects of each operation can be compared in real time.

---

## Assignment Objective

Apply Canny edge detection and morphological operations (dilation and erosion) to a video source, and display the results in real time using OpenCV.

---

## Scenario Summary

Instead of a live webcam feed, this project uses a pre-recorded video file named `IMG_3238.MOV`. The script processes each frame of the video, converts it to grayscale, detects edges using the Canny algorithm, and then applies dilation and erosion to the edge output. All four stages — original, edges, dilated, and eroded — are shown in separate windows.

---

## Files Included

| File | Description |
|---|---|
| `edge_detection.py` | Main Python script that processes the video |
| `IMG_3238.MOV` | Recorded video file used as input |
| `README.md` | Project documentation (this file) |
| `requirements.txt` | List of required Python libraries |

---

## Tools and Libraries Used

- **Python 3** — Programming language
- **OpenCV (`cv2`)** — Computer vision library used for video capture, image processing, and display
- **NumPy** — Used to create the morphological kernel matrix

---

## Installation Instructions

Make sure Python 3 is installed, then install the required libraries by running:

```
pip install opencv-python numpy
```

Or install from the included requirements file:

```
pip install -r requirements.txt
```

---

## How to Run the Project

1. Place `edge_detection.py` and `IMG_3238.MOV` in the same folder.
2. Open a terminal or command prompt in that folder.
3. Run the script:

```
python edge_detection.py
```

4. Four windows will open and display the video processing in real time.
5. Press **q** to quit and close all windows.

> **Important:** `IMG_3238.MOV` must be in the same folder as `edge_detection.py`. If the file is missing or in a different location, the script will print an error message and exit.

---

## What the Program Does (Step by Step)

1. **Loads the recorded video file** — Opens `IMG_3238.MOV` using `cv2.VideoCapture` and confirms the file was found.
2. **Reads each frame** — Loops through the video one frame at a time using `cap.read()`.
3. **Resizes the display if needed** — If the frame is wider than 720 pixels (common with iPhone video), it is scaled down proportionally so the windows fit on screen.
4. **Converts each frame to grayscale** — Uses `cv2.cvtColor` with `cv2.COLOR_BGR2GRAY` because Canny edge detection requires a single-channel image.
5. **Applies Canny edge detection** — Uses `cv2.Canny(gray_frame, 100, 200)` to detect edges based on pixel intensity gradients.
6. **Applies dilation** — Uses `cv2.dilate(edges, kernel, iterations=1)` with a 5×5 kernel to expand edge regions.
7. **Applies erosion** — Uses `cv2.erode(edges, kernel, iterations=1)` with a 5×5 kernel to shrink edge regions.
8. **Displays four windows in real time** — Shows the original frame, edge output, dilated edges, and eroded edges side by side.
9. **Exits when q is pressed** — Monitors for a keypress each frame; pressing **q** breaks the loop and ends the program.

---

## Output Windows Explained

| Window | What It Shows |
|---|---|
| **Original Frame** | The unmodified color video frame as captured from the file |
| **Edges** | The raw output of Canny edge detection — white lines on a black background mark detected boundaries |
| **Dilated Edges** | Edges after dilation — boundaries appear thicker and nearby gaps between edge segments are filled in |
| **Eroded Edges** | Edges after erosion — boundaries appear thinner and small noise dots are removed |

---

## Observations

- **Canny edge detection** identifies the boundaries between objects by finding areas where pixel intensity changes sharply. It works well for detecting outlines of shapes, people, and objects.
- **Dilation** makes edges thicker and more connected. This is useful when edge segments are broken or when you want a bolder representation of boundaries.
- **Erosion** refines the edge structure by removing thin or small features. This reduces noise and helps isolate the most significant edges in the image.

Comparing the four windows side by side makes it clear how each operation changes the appearance of the detected edges.

---

## Troubleshooting

**The video does not open:**
- Confirm that `IMG_3238.MOV` is in the same folder as `edge_detection.py`.
- Check that the filename is spelled exactly as shown, including capitalization and the `.MOV` extension.
- Run the script from the folder that contains both files.

**OpenCV is not recognized or not installed:**
- Run `pip install opencv-python numpy` in your terminal.
- Make sure you are using the same Python environment where the libraries were installed.

**The video windows are too large for your screen:**
- Open `edge_detection.py` and find the line: `MAX_DISPLAY_WIDTH = 720`
- Lower this number (for example, `640` or `540`) to make the windows smaller.

---

## References

GeeksforGeeks. (n.d.). *Erosion and dilation of images using OpenCV in Python*. Retrieved from https://www.geeksforgeeks.org/erosion-dilation-images-using-opencv-python/

GeeksforGeeks. (n.d.). *Implement Canny edge detector in Python using OpenCV*. Retrieved from https://www.geeksforgeeks.org/implement-canny-edge-detector-in-python-using-opencv/

ProgrammingKnowledge. (2020). *Canny edge detection OpenCV Python tutorial* [Video]. YouTube. Retrieved from https://www.youtube.com/watch?v=sRFM5IEqR2w
