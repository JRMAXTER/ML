import cv2
import numpy as np

def detectar_formas(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 1)
    _, thresh = cv2.threshold(blur, 100, 255, cv2.THRESH_BINARY)

    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area < 300:
            continue

        peri = cv2.arcLength(cnt, True)
        approx = cv2.approxPolyDP(cnt, 0.04 * peri, True)

        x, y, w, h = cv2.boundingRect(approx)

        if len(approx) == 3:
            forma = "Triangulo"
        elif len(approx) == 4:
            aspect_ratio = w / float(h)
            if 0.95 < aspect_ratio < 1.05:
                forma = "Cuadrado"
            else:
                forma = "Rectangulo"
        else:
            forma = "Circulo"

        cv2.drawContours(img, [approx], -1, (0, 255, 0), 3)
        cv2.putText(img, forma, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 255, 0), 2)

    return img