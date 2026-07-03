🧠 NeuroMind AI

A Brain-Inspired AI Assistant with Face Recognition, Voice Interaction, and Long-Term Memory

NeuroMind AI is a personal AI assistant inspired by how the human brain perceives, remembers, and communicates. It combines computer vision, speech recognition, long-term memory, and a local large language model to create a personalized assistant that learns from interactions over time.

Project Status: Prototype (Active Development)

⸻

✨ Features

* 🎤 Voice-Based Interaction
    * Speak naturally with the assistant.
    * Speech-to-text input.
    * Human-like text-to-speech responses.
* 🧠 Brain-Inspired Memory
    * Stores important information shared by the user.
    * Retrieves relevant memories during conversations.
    * Persistent memory across sessions.
* 🤖 Local AI Brain
    * Powered by a local LLM through Ollama.
    * Conversations remain private.
    * No cloud dependency for reasoning.
* 👤 Face Recognition
    * Detects and recognizes known users.
    * Loads personalized memories based on identity.
    * Camera module can be enabled or disabled depending on system performance.
* 💬 Natural Conversation
    * Maintains context during interactions.
    * Uses stored memories to provide personalized responses.

⸻

🧬 Project Vision

NeuroMind AI is more than a chatbot.

The long-term goal is to build an AI system inspired by human cognition—one that can:

* Learn continuously.
* Form long-term memories.
* Adapt through experience.
* Understand people through multiple senses.
* Move toward brain-inspired artificial intelligence.

⸻

🏗️ Current Architecture

                NeuroMind AI

        Speech Input (Microphone)
                 │
                 ▼
        Speech Recognition
                 │
                 ▼
        Long-Term Memory
                 │
                 ▼
          Local LLM (Ollama)
                 │
                 ▼
        Response Generation
                 │
                 ▼
          Human-like Voice

Optional Vision Module:


Camera
   │
   ▼
Face Recognition
   │
   ▼
User Identification
   │
   ▼
Memory Retrieval


📂 Project Structure

NeuroMindAi/

├── brain.py
├── advanced_memory.py
├── memory.py
├── speech.py
├── voice.py
├── face_recognizer.py
├── main.py
├── brain.json
├── long_memory.json
│
├── database/
│   └── faces/
│
└── README.md



🛠️ Technologies Used

* Python
* OpenCV
* InsightFace
* Ollama
* Llama 3.2
* FAISS
* Sentence Transformers
* SpeechRecognition
* Edge TTS / pyttsx3

⸻

🧠 Memory System

NeuroMind stores information provided by the user and retrieves relevant memories during future conversations.

Examples:

* Interests
* Goals
* Personal preferences
* Ongoing projects
* Previous conversations

This creates a more personalized interaction instead of treating every conversation as a fresh start.

⸻

🎙️ Voice Interaction

The assistant supports:

* Speech-to-text input
* AI-generated responses
* Human-like voice output

Current workflow:

Speak
   ↓
Speech Recognition
   ↓
LLM Reasoning
   ↓
Voice Response


👁️ Computer Vision

The vision module can:

* Detect faces
* Recognize known users
* Connect identities with stored memories

The camera module is currently optional and can be disabled to improve performance while developing voice and memory features.

⸻

🚀 Future Roadmap

* Brain-inspired memory architecture
* Working, episodic, and semantic memory
* Emotion recognition
* Multithreaded vision system
* Real-time streaming responses
* Tool use (calculator, notes, file management)
* Desktop interface
* Continual learning
* Autonomous planning
* Research-focused NeuroAI architecture

⸻

🎯 Purpose

This project is an exploration of how ideas from neuroscience can inspire future AI systems.

Rather than focusing only on conversation, NeuroMind aims to investigate how memory, perception, and continual learning can work together in a single intelligent assistant.

⸻

📌 Current Status

* ✅ Voice interaction
* ✅ Local LLM integration
* ✅ Long-term memory
* ✅ Face recognition prototype
* ✅ Personalized conversations
* 🚧 Advanced reasoning
* 🚧 Brain-inspired memory architecture
* 🚧 Continual learning

⸻

📄 License

This project is currently intended for educational, research, and personal development purposes.

⸻

Author

Priyanshu Maity
High School Student | AI Builder | Aspiring Computer Scientist

Building brain-inspired AI systems that combine artificial intelligence, memory, and neuroscience to explore the future of intelligent assistants.