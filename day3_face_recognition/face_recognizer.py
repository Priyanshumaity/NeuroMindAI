import cv2
import insightface
import os
import numpy as np


class FaceRecognizer:
    def __init__(self):

        print("Loading AI face model...")

        self.model = insightface.app.FaceAnalysis(name="buffalo_l")

        self.model.prepare(ctx_id=-1, det_size=(320, 320))

        self.known_faces = {}

        self.load_database()

    def load_database(self):

        folder = "database/faces"

        for file in os.listdir(folder):
            path = os.path.join(folder, file)

            img = cv2.imread(path)

            faces = self.model.get(img)

            if len(faces) > 0:
                embedding = faces[0].embedding

                name = file.split(".")[0]

                self.known_faces[name] = embedding

                print(name, "loaded ✅")

    def recognize(self, frame):

        faces = self.model.get(frame)

        results = []

        for face in faces:
            embedding = face.embedding

            name = "Unknown"

            for saved_name, saved_embedding in self.known_faces.items():
                similarity = np.dot(embedding, saved_embedding) / (
                    np.linalg.norm(embedding) * np.linalg.norm(saved_embedding)
                )

                if similarity > 0.5:
                    name = saved_name

            results.append((face.bbox.astype(int), name))

        return results
