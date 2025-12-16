# Hand Gesture Sample Images

This folder contains sample/placeholder images for the hand gesture recognition dataset.

## Gesture Classes

| ID | Gesture |
|----|---------|
| 0  | FIVE    |
| 1  | FOUR    |
| 2  | LIKE    |
| 3  | NONE    |
| 4  | OK      |
| 5  | PEACE   |

## Setup

### Option 1: Generate Placeholder Images (Quick Start)

Run the script to generate random colored placeholder images with labels:

```bash
python generate_samples.py
```

This creates folders for each gesture with sample images. Useful for testing the pipeline.

### Option 2: Use Real Hand Images

1. Create folders named: `FIVE`, `FOUR`, `LIKE`, `NONE`, `OK`, `PEACE`
2. Add your hand gesture photos (JPG/PNG format) to each folder
3. Resize images to 128×128 pixels (or update `main.py` target_size parameter)

## Directory Structure

After running `generate_samples.py`:

```
gesture_samples/
├── generate_samples.py
├── FIVE/
│   ├── FIVE_001.jpg
│   ├── FIVE_002.jpg
│   └── ...
├── FOUR/
├── LIKE/
├── NONE/
├── OK/
└── PEACE/
```

## Using with Training Script

Update `main.py` to point to this directory:

```python
training_set = train_datagen.flow_from_directory('gesture_samples',  # Points here
                                                 target_size=(128, 128),
                                                 batch_size=32,
                                                 class_mode='categorical')
```

## Notes

- Placeholder images are random colored blocks with text labels (for quick testing)
- For production, replace with actual hand gesture photographs
- Ensure consistent image sizes and format
- Use balanced datasets (similar number of images per gesture class)

