import cv2
from face_recognizer import FaceRecognizer


print("""
=====================
🧠 NeuroMind AI
👁️ Face Recognition
=====================
""")


camera = cv2.VideoCapture(0)

camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)

camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)


ai = FaceRecognizer()

frame_count = 0
last_people = []

while True:
    success, frame = camera.read()

    if not success:
        break

    frame_count += 1

    if frame_count % 3 == 0:
        last_people = ai.recognize(frame)

    people = last_people

    for box, name in people:
        x1, y1, x2, y2 = box

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

        cv2.putText(
            frame, name, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2
        )

    cv2.imshow("NeuroMind AI", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


camera.release()
cv2.destroyAllWindows()
