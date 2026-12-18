"""
BT-101 Assignment 1: Water Analysis and Hardness Calculation
Hardness is reported as mg/L (ppm) as CaCO3.
"""

def main():
    print("WATER QUALITY ANALYSIS - EDTA TITRATION")
    try:
        sample_ml = float(input("Enter water sample volume (mL): "))
        edta_ml = float(input("Enter EDTA volume consumed (mL): "))
        molarity = float(input("Enter EDTA molarity (mol/L): "))
        if sample_ml <= 0 or edta_ml < 0 or molarity < 0:
            raise ValueError("Volumes and molarity must be non-negative; sample volume must be positive.")

        hardness = edta_ml * molarity * 100000 / sample_ml
        print(f"\nTotal hardness = {hardness:.2f} mg/L (ppm) as CaCO3")

        # Common classification scale; boundaries may vary by reference.
        if hardness < 60:
            category = "Soft"
        elif hardness < 120:
            category = "Moderately hard"
        elif hardness < 180:
            category = "Hard"
        else:
            category = "Very hard"
        print("Water category:", category)

        print("\nOPTIONAL: hardness contribution")
        choice = input("Calculate temporary/permanent hardness percentages? (y/n): ").strip().lower()
        if choice == "y":
            temporary = float(input("Temporary hardness (mg/L as CaCO3): "))
            permanent = float(input("Permanent hardness (mg/L as CaCO3): "))
            total = temporary + permanent
            if temporary < 0 or permanent < 0 or total <= 0:
                raise ValueError("Hardness values must be non-negative and their sum must be positive.")
            print(f"Temporary hardness contribution = {temporary / total * 100:.2f}%")
            print(f"Permanent hardness contribution = {permanent / total * 100:.2f}%")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
