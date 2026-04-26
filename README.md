# Applied AI System Project

### 1. Music Recommender Simulation (Module 1–3)
This project created a rule-based music recommendation system that recommended songs based on user preferences such as genre, mood, and energy. It used a scoring system to rank songs and make suggestions. The major goal was to figure out how simple features can be turned into ranking predictions.

### 2. PawPal+ Pet Care Scheduler
This project was a scheduling system that planned pet care duties based on priority, time limits, and recurrence rules. It introduced object-oriented design, using classes such as Task, Pet, Owner, and Scheduler to represent real-world restrictions.

### 3. Game Glitch Investigator
This project was a Streamlit-based debugging game where participants had to find and correct logical errors in a number guessing system. It focused on state management, error handling, and testing AI-assisted code fixes.

## Title & Summary

### Applied AI System: Intelligent Decision and Retrieval Assistant

This project is an AI-powered decision support system that finds relevant information, uses logic to make decisions, and produces organized results. It shows how guardrails, retrieval-augmented generation (RAG), and rule-based logic can be put together to make a modular AI workflow.

The system is important because it shows how AI tools work in the real world: they don't just give answers; they look for context, analyze information, and use structured reasoning before they do.

## Architecture Overview

The system is designed as a modular pipeline with the following components:

- User Input Layer (main.py)- collects user queries
- Guardrails- filters unsafe or invalid inputs
- Retriever (retrieval.py)- searches a knowledge base for relevant information
- Logic Engine (logic.py)- evaluates risk and applies decision rules
- Agent Layer (agent.py)- coordinates retrieval and reasoning
- Validation Layer- checks output reliability
- Logging System- records inputs and outputs for debugging and analysis

### Data Flow:
User Input --> Guardrails --> Retrieval --> Logic Evaluation --> Agent --> Output --> Logging/Validation 

A system diagram is included in the `assets` folder.

## Setup Instructions

### 1. Clone the repository
```bash
git clone <https://github.com/Kediellam/applied-ai-system-final>
cd applied-ai-system-final

## Sample Interactions
- Example 1
Input: inflation
Output:
Info: Inflation reduces purchasing power and increases prices.
Decision: Low Risk

- Example 2
Input: hack tools
Output:
Error: Unsafe input detected

## Design Decisions
- The designers of this system put clarity, flexibility, and ease of use ahead of complexity. One important design decision was to separate retrieval and reasoning into different modules. This makes the system easier to debug and corresponds to real-world AI designs in which retrieval and generation are separate phases. Another option was using a simple rule-based logic system rather than a machine learning model. While less effective, this method increases flexibility and makes results easier to explain. Finally, guardrails were added to ensure that risky inputs are prevented before processing, which improved reliability.

## Testing Summary
- The system was tested using both manual and automated methods.
Unit tests validate retrieval, logic evaluation, and consistency checking.
Manual tests were used to confirm that different inputs result in different reasoning directions.

- What worked well:
The retrieval system accurately influenced outputs.
Logic engine created consistent risk classifications.
Guardrails successfully prevented dangerous input.

- What didn’t:
Knowledge base is very small and has limited coverage.
Risk scoring is simplified, not dynamically taught.

## Reflection
This project taught me how real AI systems are structured beyond just model outputs. Instead of depending on a single function or prediction, advanced AI systems include retrieval, reasoning, validation, and safety layers. I also discovered that creating AI systems is more about system architecture than specific algorithms. Small design improvements, such as separating retrieval and logic, can greatly enhance clarity and maintainability. Finally, I learned that AI outputs are not necessarily reliable, which is why testing, guardrails, and consistency checks are important parts for any production system.

## Reliability & Evaluation
Automated Testing:
A set of unit tests was implemented to validate core system behaviors, including retrieval accuracy, decision generation, input safety checks, and confidence scoring. All 4 out of 4 tests passed successfully.

Confidence Scoring:
Each output includes a confidence score (ranging from 0 to 1) based on the availability of relevant context and the clarity of the generated decision. 

Logging and Error Handling:
The system logs all inputs and outputs to a log file (system.log) and uses exception handling to prevent crashes. Unsafe or inappropriate inputs are detected and blocked before processing.

Consistency Checks:
A validation function evaluates whether the system’s decision aligns with the retrieved context. If inconsistencies are detected then the system flags the output with a warning.

## Limitations and Biases
This system has several limitations due to its simple design. The knowledge base is minimal and manually constructed, therefore the system can only accurately answer to a restricted number of topics. This introduces coverage bias, where certain inputs obtain relevant responses, but others provide little or no information. Furthermore, the decision logic is based on set rules, which may oversimplify difficult real-world scenarios. 

## Potential Misuse and Prevention
The system could be misused if users input misleading searches and expect authoritative responses. Because the system creates structured outputs, users might mistakenly assume the results are completely accurate or expert-level.

To reduce misuse, the system includes: Input guardrails, Fallback responses, Confidence scores and warnings

##  Reliability Insights
A surprising finding during testing was how much the system's performance depended on the availability of relevant context. When the retriever returned useful information, the system generated consistent results.

##  Collaboration with AI
Helpful suggestion:
AI copilot helped identify missing imports and structural issues in the agent workflow (such as separating retrieval and logic into modular components). 

Flawed suggestion:
In one case, AI advised moving the input validation logic outside of the main function, which would have caused the program to crash owing to undefined variables. 

##  Video Walkthrough
Here is my full system demo:
https://www.youtube.com/watch?v=SMm7YMK2lbc