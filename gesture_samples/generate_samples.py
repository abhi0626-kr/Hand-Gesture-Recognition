"""
Generate hand gesture images for each class.
Creates visual representations of hand gestures.
For production, replace with real hand photos from datasets like:
  - LeapGestureDB
  - Hand Gesture Dataset (Kaggle)
  - EgoGesture
"""

import os
from PIL import Image, ImageDraw
import numpy as np

# Define gesture classes
GESTURES = {
    0: 'FIVE',
    1: 'FOUR',
    2: 'LIKE',
    3: 'NONE',
    4: 'OK',
    5: 'PEACE'
}

# Create base directory if needed
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def draw_hand_gesture(gesture_name):
    """Draw simple hand gesture representations."""
    img = Image.new('RGB', (128, 128), color=(240, 240, 240))
    draw = ImageDraw.Draw(img)
    
    # Draw hand outline (palm + fingers)
    center_x, center_y = 64, 64
    
    if gesture_name == 'FIVE':
        # Open hand - 5 fingers up
        draw.ellipse([30, 40, 98, 100], fill=(200, 150, 100), outline=(0, 0, 0), width=2)  # Palm
        # Draw 5 fingers
        for i in range(5):
            x = 35 + i * 13
            draw.rectangle([x, 20, x+8, 40], fill=(200, 150, 100), outline=(0, 0, 0), width=2)
    
    elif gesture_name == 'FOUR':
        # 4 fingers up (thumb down)
        draw.ellipse([30, 40, 98, 100], fill=(200, 150, 100), outline=(0, 0, 0), width=2)  # Palm
        # Draw 4 fingers
        for i in range(4):
            x = 38 + i * 13
            draw.rectangle([x, 20, x+8, 40], fill=(200, 150, 100), outline=(0, 0, 0), width=2)
        # Thumb to side
        draw.rectangle([25, 50, 35, 65], fill=(200, 150, 100), outline=(0, 0, 0), width=2)
    
    elif gesture_name == 'LIKE':
        # Thumbs up
        draw.ellipse([35, 55, 95, 95], fill=(200, 150, 100), outline=(0, 0, 0), width=2)  # Fist
        draw.rectangle([55, 25, 75, 55], fill=(200, 150, 100), outline=(0, 0, 0), width=2)  # Thumb up
    
    elif gesture_name == 'NONE':
        # Closed fist
        draw.ellipse([30, 35, 98, 103], fill=(200, 150, 100), outline=(0, 0, 0), width=2)
        draw.text((40, 55), "FIST", fill=(0, 0, 0))
    
    elif gesture_name == 'OK':
        # OK sign - thumb and finger circle
        draw.ellipse([35, 35, 85, 85], fill=(200, 150, 100), outline=(0, 0, 0), width=3)  # Circle
        # Remaining fingers up
        for i in range(3):
            draw.rectangle([55 + i*12, 20, 63 + i*12, 35], fill=(200, 150, 100), outline=(0, 0, 0), width=2)
    
    elif gesture_name == 'PEACE':
        # Peace sign - V shape (2 fingers up)
        draw.ellipse([40, 60, 90, 105], fill=(200, 150, 100), outline=(0, 0, 0), width=2)  # Palm
        # Two fingers up forming V
        draw.rectangle([45, 20, 55, 60], fill=(200, 150, 100), outline=(0, 0, 0), width=2)  # Finger 1
        draw.rectangle([73, 20, 83, 60], fill=(200, 150, 100), outline=(0, 0, 0), width=2)  # Finger 2
    
    # Add label
    draw.text((40, 110), gesture_name, fill=(0, 0, 0))
    
    return img

def create_sample_images(num_per_class=10):
    """
    Generate hand gesture images for each class.
    
    Args:
        num_per_class: Number of sample images to create per gesture
    """
    for gesture_id, gesture_name in GESTURES.items():
        # Create folder for each gesture
        gesture_folder = os.path.join(BASE_DIR, gesture_name)
        os.makedirs(gesture_folder, exist_ok=True)
        
        # Create sample images with slight variations
        for i in range(num_per_class):
            img = draw_hand_gesture(gesture_name)
            
            # Add slight rotation/variation for data augmentation simulation
            if i > 0:
                angle = np.random.randint(-15, 15)
                img = img.rotate(angle, expand=False, fillcolor=(240, 240, 240))
            
            # Save image
            filename = os.path.join(gesture_folder, f"{gesture_name}_{i+1:03d}.jpg")
            img.save(filename)
            print(f"Created: {filename}")
    
    print(f"\nGenerated {num_per_class} sample images per gesture class.")
    print(f"Folders created: {', '.join(GESTURES.values())}")
    print("\n⚠️  NOTE: These are simple visual representations.")
    print("For production training, use real hand gesture photos from:")
    print("  • Kaggle: 'Hand Gesture Dataset'")
    print("  • GitHub: 'LeapGestureDB'")
    print("  • Research datasets with actual hand photos")

if __name__ == "__main__":
    create_sample_images(num_per_class=5)
