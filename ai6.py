# ============================================================
# AI Assignment 6: Expert System - Medical Diagnosis
# ============================================================
# THEORY:
# An Expert System mimics a human expert's decision-making.
# Components:
#   1. Knowledge Base  : IF-THEN rules (domain knowledge)
#   2. Inference Engine: Applies rules to facts (forward chaining)
#   3. Working Memory  : User-provided symptoms (facts)
#   4. User Interface  : Input/output
#
# Example: Diagnose a disease based on symptoms entered by user.

# ============================================================

# Knowledge Base: disease -> required symptoms + supporting symptoms

knowledge_base = {
    "Common Cold": {
        "required": ["runny nose", "sneezing"],
        "supporting": ["mild fever", "sore throat", "cough", "fatigue"]
    },
    "Influenza": {
        "required": ["high fever", "body aches"],
        "supporting": ["fatigue", "cough", "sore throat", "headache", "chills"]
    },
    "COVID-19": {
        "required": ["fever"],
        "supporting": ["dry cough", "fatigue", "loss of taste", "loss of smell",
                       "shortness of breath", "headache"]
    },
    "Malaria": {
        "required": ["high fever", "chills"],
        "supporting": ["sweating", "headache", "nausea", "body aches"]
    },
    "Typhoid": {
        "required": ["prolonged fever"],
        "supporting": ["stomach pain", "headache", "fatigue", "loss of appetite"]
    }
}

# All symptoms list (for display)
all_symptoms = sorted(set(
    s
    for disease in knowledge_base.values()
    for s in disease["required"] + disease["supporting"]
))

# Inference Engine: forward chaining
def diagnose(symptoms):
    results = []
    for disease, rules in knowledge_base.items():
        required   = rules["required"]
        supporting = rules["supporting"]

        # All required symptoms must be present
        if not all(s in symptoms for s in required):
            continue

        # Count how many supporting symptoms match
        matched = [s for s in supporting if s in symptoms]

        # At least 1 supporting symptom needed
        if len(matched) < 1:
            continue

        total   = len(required) + len(supporting)
        matched_count = len(required) + len(matched)
        confidence = round((matched_count / total) * 100, 1)
        results.append((disease, confidence, matched))

    results.sort(key=lambda x: x[1], reverse=True)
    return results

# ======================== MAIN ==============================
if __name__ == "__main__":
    print("=" * 50)
    print("     Medical Diagnosis Expert System")
    print("=" * 50)

    while True:
        print("\nAvailable Symptoms:")
        for i, s in enumerate(all_symptoms, 1):
            print(f"  {i:2}. {s}")

        print("\nEnter symptom numbers separated by commas (e.g. 1,3,5):")
        raw = input("Your symptoms: ").strip()

        try:
            indices = [int(x.strip()) - 1 for x in raw.split(',')]
            symptoms = [all_symptoms[i] for i in indices if 0 <= i < len(all_symptoms)]
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue

        print("\nSymptoms entered:", ', '.join(symptoms))

        results = diagnose(symptoms)

        print("\n--- Diagnosis Results ---")
        if not results:
            print("No matching disease found. You appear to be healthy.")
        else:
            print(f"{'Rank':<5} {'Disease':<20} {'Confidence':<12} {'Matched Symptoms'}")
            print("-" * 65)
            for rank, (disease, conf, matched) in enumerate(results, 1):
                print(f"  {rank:<4} {disease:<20} {conf:>5}%       {', '.join(matched)}")
            print(f"\nMost likely diagnosis: {results[0][0]} ({results[0][1]}% confidence)")
            print("\nDISCLAIMER: This is for educational use only.")
            print("Please consult a real doctor for medical advice.")

        again = input("\nRun again? (yes/no): ").strip().lower()
        if again not in ('yes', 'y'):
            print("Thank you. Stay healthy!")
            break