import cv2
from detector_formas import detectar_formas

def main():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("No se pudo acceder a la cámara.")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Procesar el frame con la función que reconoce formas
        frame_detectado = detectar_formas(frame)

        cv2.imshow("Detección de Formas (Webcam)", frame_detectado)

        # Presiona Q para salir
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
