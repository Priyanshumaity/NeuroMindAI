from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import json
import os


class AdvancedMemory:
    def __init__(self):

        self.model = SentenceTransformer("all-MiniLM-L6-v2")

        self.index = faiss.IndexFlatL2(384)

        self.memories = []

        self.load()

    def load(self):

        if os.path.exists("long_memory.json"):
            with open("long_memory.json", "r") as f:
                self.memories = json.load(f)

            if self.memories:
                vectors = self.model.encode(self.memories)

                self.index.add(np.array(vectors))

    def remember(self, text):

        self.memories.append(text)

        vector = self.model.encode([text])

        self.index.add(np.array(vector))

        with open("long_memory.json", "w") as f:
            json.dump(self.memories, f, indent=4)

    def recall(self, query):

        if len(self.memories) == 0:
            return []

        vector = self.model.encode([query])

        _, ids = self.index.search(np.array(vector), 3)

        return [self.memories[i] for i in ids[0]]
