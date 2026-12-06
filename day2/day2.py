import cv2
import numpy as np

# 1. Create a 400x600 (Height=400, Width=600) pure Blue image in BGR
img = np.zeros((400, 600, 3), dtype=np.uint8)
img[:] = (255, 50, 244)  # Fill entire image with Blue (B=255, G=50, R=244)

# 2. Inspect image properties
print("Shape (Height, Width, Channels):", img.shape)
print("Data type:", img.dtype)
print("Top-left pixel BGR value:", img[0, 0])

# 3. Manipulate pixels using NumPy slicing: img[y_start:y_end, x_start:x_end]
# Draw a Green rectangle in the middle (rows 100 to 300, cols 150 to 450)
img[100:300, 150:450] = (0, 255, 0)

# Draw a Red square inside it (rows 150 to 250, cols 250 to 350)
img[150:250, 250:350] = (0, 0, 255)

# 4. Save the result to your day2 folder
cv2.imwrite("my_first_image.png", img)
print("Saved my_first_image.png successfully!")

# 5. Display the image in a window (Press any key to close)
cv2.imshow("Day 2 - Pixel Manipulation", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
