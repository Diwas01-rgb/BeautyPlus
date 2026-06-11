# app/ai/skin_analyzer.py
# This is the AI brain of BeautyPlus
# It reads a face photo and detects skin tone, skin type, and undertone

import cv2
import numpy as np
from pathlib import Path

# Load OpenCV's built-in face detector
FACE_CASCADE = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# ITA angle ranges map to Monk Skin Tone Scale (1=lightest, 10=darkest)
ITA_TO_MONK = [
    (55, 1),
    (41, 2),
    (28, 3),
    (19, 4),
    (10, 5),
    (0,  6),
    (-10, 7),
    (-20, 8),
    (-30, 9),
    (-999, 10),
]


def detect_face(image):
    """Step 1: Find the face in the photo"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    faces = FACE_CASCADE.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(80, 80)
    )
    if len(faces) == 0:
        return False, None

    # Use the biggest face found
    x, y, w, h = sorted(faces, key=lambda f: f[2] * f[3], reverse=True)[0]
    face = image[y:y + h, x:x + w]
    return True, face


def get_skin_pixels(face):
    """Step 2: Sample pixels from forehead, left cheek, right cheek"""
    h, w = face.shape[:2]
    pixels = []

    # Sample zones: (top%, bottom%, left%, right%)
    zones = [
        (0.08, 0.20, 0.35, 0.65),  # forehead
        (0.35, 0.55, 0.05, 0.25),  # left cheek
        (0.35, 0.55, 0.75, 0.95),  # right cheek
    ]

    for y1p, y2p, x1p, x2p in zones:
        patch = face[int(h*y1p):int(h*y2p), int(w*x1p):int(w*x2p)]
        if patch.size > 0:
            pixels.extend(patch.reshape(-1, 3).tolist())

    return np.array(pixels, dtype=np.float32)


def get_ita_and_color(pixels):
    """Step 3: Calculate ITA angle and dominant skin color"""
    mean = np.mean(pixels, axis=0).astype(np.uint8)
    mean_img = mean.reshape(1, 1, 3)

    lab = cv2.cvtColor(mean_img, cv2.COLOR_BGR2LAB)
    L, a, b = lab[0, 0]

    # Normalize LAB values
    L_norm = (L / 255.0) * 100.0
    b_norm = float(b) - 128.0
    if abs(b_norm) < 0.001:
        b_norm = 0.001

    ita = np.degrees(np.arctan((L_norm - 50.0) / b_norm))

    # Convert to hex color
    r, g, bv = int(mean[2]), int(mean[1]), int(mean[0])
    hex_color = f"#{r:02X}{g:02X}{bv:02X}"

    return round(float(ita), 2), hex_color


def get_monk_scale(ita):
    """Step 4: Convert ITA angle to Monk scale 1-10"""
    for threshold, monk in ITA_TO_MONK:
        if ita > threshold:
            return monk
    return 10


def get_undertone(pixels):
    """Step 5: Detect warm, cool, or neutral undertone"""
    mean = np.mean(pixels, axis=0)
    diff = float(mean[2]) - float(mean[0])  # Red - Blue

    if diff > 20:
        return "warm"
    elif diff < -10:
        return "cool"
    else:
        return "neutral"


def get_skin_type(face):
    """Step 6: Detect oily, dry, combination, or normal skin"""
    gray = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
    variance = float(cv2.Laplacian(gray, cv2.CV_64F).var())

    if variance < 80:
        return "oily"
    elif variance < 200:
        return "combination"
    elif variance < 500:
        return "normal"
    else:
        return "dry"


def analyze_image(image_path: str) -> dict:
    """
    MAIN FUNCTION - Run full skin analysis on a face photo.
    Call this from the API. Returns all results as a dictionary.
    """

    # Load image
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError("Could not open the image file.")

    # Resize for consistent results
    image = cv2.resize(image, (640, 640))

    # Detect face
    found, face = detect_face(image)
    if not found:
        raise ValueError(
            "No face detected in the photo. "
            "Please use a clear, front-facing photo in good lighting."
        )

    # Run all analysis steps
    pixels = get_skin_pixels(face)
    ita, hex_color = get_ita_and_color(pixels)
    monk = get_monk_scale(ita)
    undertone = get_undertone(pixels)
    skin_type = get_skin_type(face)

    return {
        "monk_scale": monk,
        "ita_angle": ita,
        "skin_type": skin_type,
        "undertone": undertone,
        "dominant_color": hex_color,
    }