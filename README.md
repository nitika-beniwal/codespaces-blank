 # 🧠 BrainStack  
### A Gamified Learning System for Problem Solving & Programming

BrainStack is a Python-based, text-adventure game that turns the fundamentals of **problem solving and programming** into an interactive journey.  
Instead of memorizing concepts, players complete quests, answer challenges, fight logic-based bosses, and level up as they progress through a fantasy storyline.

---

## 🚀 Features
- Story-driven gameplay (fantasy world: Logicia)
- XP and Leveling System
- Challenges covering:
  - Algorithms
  - Flowcharts
  - Variables and Data Types
  - Operators
  - Loops
  - Debugging
- Boss battles based on logical reasoning
- Interactive input-based questions
- Expandable game structure (chapters can be added)

---

## 🛠️ Tech Stack
- **Language:** Python 3.x  
- **Tools/IDE:** VS Code, PyCharm, Jupyter Notebook, or any Python IDE  
- **Programming Concepts Used:**
  - Input/Output
  - Conditional statements
  - Loops
  - Functions
  - Dictionaries (for player stats)
  - Basic game logic

---

## 📂 Project Structure
 BrainStack/

├── brainstack.py        # Main game script
├── README.md            # Project documentation
└── assets/              # (Optional) Future images, character art, etc.


## ▶️ How to Run the Game

### **1. Install Python**
Download Python from:  
https://www.python.org/downloads/

Make sure Python is added to PATH.

### **2. Clone the Repository**
```bash
git clone https:https://github.com/nitika-beniwal/brainstack

3. Navigate to the Project Folder
cd BrainStack
4. Run the Game
📘 Code Overview

Player Data
player = {
    "name": "Nix",
    "XP": 0,
    "Level": 1,
    "Logic": 10,
    "Algorithm": 5,
    "Coding": 0,
    "Debug": 2
}
Level-Up Logic
def level_up():
    if player["XP"] >= player["Level"] * 50:
        player["Level"] += 1
        player["Logic"] += 5
        player["Algorithm"] += 5
        player["Coding"] += 5
Story Chapters

The game is divided into chapters:
	•	Chapter 1 → Problem Solving Basics
	•	Chapter 2 → Variables & Operators
	•	Chapter 3 → Loops
	•	Chapter 4 → Debugging
	•	Chapter 5 → Final Boss (Chaos Loop)

⸻

📈 Future Enhancements
	•	Save & Load game system
	•	GUI/Visual version using Tkinter or Pygame
	•	More characters & classes
	•	Branching storylines
	•	Difficulty modes
	•	Audio support

⸻

👤 Author

Nitika Beniwal
B.Tech CSE (AI/ML)
VIT Bhopal

⸻

📄 License

This project is open-source. Feel free to modify and enhance it.
