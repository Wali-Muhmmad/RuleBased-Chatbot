# AuraEngine: Multi-Lingual Rule-Based Chatbot

This is a clean, modular, and collision-free CLI chatbot built using pure Python. The project has been designed to meet all Phase 1 requirements for the DecodeLabs virtual AI internship.

---

## Technical Specifications and Requirements

The codebase strictly adheres to the following operational criteria:

* **Continuous Execution**: Driven by a standard while loop to keep the terminal session active until closed.
* **Input Sanitization**: All user inputs are automatically processed with .lower().strip() to prevent formatting errors and logic bypasses.
* **Data Structure**: Uses native Python dictionaries to house over 1000 total intent mappings, ensuring constant time complexity O(1) for response generation.
* **Fallback Safety**: Implements a secure default response mechanism via dictionary .get() methods for any unmapped inputs.
* **Exit Strategy**: Includes specific system signals (exit, quit, bye) to terminate execution threads gracefully.

---

## File Structure and Decoupled Architecture

To follow proper separation of concerns, the dataset is completely separated from the main runtime application script:

* **app.py**: Contains the primary execution logic, user input pipelines, runtime telemetry tracking, and dictionary evaluation.
* **english.py**: Houses 500+ explicit intent pairs for English responses.
* **roman_urdu.py**: Houses 500+ explicit intent pairs for Roman Urdu responses.

### Key Collision Handling
With the scale reaching 1000+ total pairs, overlapping keys (such as matching greetings across languages) are expected. To prevent Python from overwriting older keys during the data merge, the engine automatically attaches contextual prefixes ('en_' and 'ur_') to the keys as they are loaded into memory. 

This ensures that no data is lost or replaced, while maintaining secondary fallback lookups across both files sequentially.

---

## How to Run and Control the System

### Prerequisites
The project relies completely on native Python libraries. No external frameworks or pip installations are required.

### Running the App
Open your terminal inside the project directory and run:
```bash
python app.py
```
###System Inputs
* Enter **uptime** to see how long the active terminal session has been running.
* Enter **exit**, **quit**, or **bye** to safely terminate the session.