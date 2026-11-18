import cv2
import pytesseract
from PIL import Image

def image_to_string(img):
    text = pytesseract.image_to_string(Image.open(img))

    return text

print(image_to_string("images/newspaper.jpg"))
