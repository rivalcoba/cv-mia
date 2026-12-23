import cv2 as cv
import numpy as np

image = np.zeros((300,500,3), dtype=np.uint8)

cv.putText(image, "Hello, OpenCV!", (50,150), cv.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
cv.imshow("Image", image)

cv.waitKey(0)

cv.destroyAllWindows()