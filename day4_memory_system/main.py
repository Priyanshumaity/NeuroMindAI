from memory import Memory


brain = Memory()


brain.add_memory("Priyanshu", "likes NeuroAI")


brain.add_memory("Priyanshu", "building AI projects")


print(brain.get_memory("Priyanshu"))
