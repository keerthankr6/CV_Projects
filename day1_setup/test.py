import cv2
import numpy as np

# Create a blank 100x100 black image with 3 color channels (BGR)
blank_image = np.zeros((100, 100, 3), dtype=np.uint8)

print("OpenCV Version:", cv2.__version__)
print("NumPy Version:", np.__version__)
print("Image Type:", type(blank_image))
print("Image Shape (Height, Width, Channels):", blank_image.shape)
