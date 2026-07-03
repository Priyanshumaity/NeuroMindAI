import cv2


print("""
=========================
🧠 NeuroMind AI Starting
👁️ Vision System Online
=========================
""")


camera = cv2.VideoCapture(0)


if not camera.isOpened():
    print("Camera not detected ❌")
    exit()


print("Camera working successfully ✅")


while True:
    success, frame = camera.read()

    if success:
        cv2.imshow("NeuroMind AI - Vision", frame)

    # Press q to quit
    if cv2.waitKey(1) == ord("q"):
        break


camera.release()

cv2.destroyAllWindows()


print("NeuroMind AI stopped")
