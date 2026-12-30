import cv2
import numpy as np
import argparse

def analyse(video, sortie):
    cap = cv2.VideoCapture(video)

    if not cap.isOpened():
        print("Impossible d'ouvrir la vidéo.")
        return

    largeur = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    hauteur = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30

    writer = cv2.VideoWriter(
        sortie,
        cv2.VideoWriter_fourcc(*"mp4v"),
        fps,
        (largeur, hauteur)
    )

    images = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        rouge1 = cv2.inRange(
            hsv, np.array([0, 100, 100]),
            np.array([10, 255, 255])
        )

        rouge2 = cv2.inRange(
            hsv, np.array([170, 100, 100]),
            np.array([180, 255, 255])
        )

        orange = cv2.inRange(
            hsv, np.array([10, 100, 100]),
            np.array([25, 255, 255])
        )

        masque = rouge1 | rouge2 | orange

        contours, _ = cv2.findContours(
            masque, cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        for contour in contours:
            if cv2.contourArea(contour) < 80:
                continue

            x, y, w, h = cv2.boundingRect(contour)
            centre = (x + w // 2, y + h // 2)

            cv2.circle(frame, centre, 25, (0, 255, 255), 2)
            cv2.arrowedLine(
                frame, (centre[0], centre[1] - 45),
                centre, (0, 255, 0), 2
            )

        writer.write(frame)
        images += 1

    cap.release()
    writer.release()

    print(f"Analyse terminée : {images} images.")
    print(f"Résultat enregistré dans : {sortie}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("video")
    parser.add_argument("--out", default="resultat.mp4")
    args = parser.parse_args()

    analyse(args.video, args.out)