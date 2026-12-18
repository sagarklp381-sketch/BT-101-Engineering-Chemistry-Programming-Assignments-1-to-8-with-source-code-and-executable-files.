"""
BT-101 Assignment 8: IR Functional Group Identification
Uses the sample ranges supplied in the assignment and a few common reference ranges.
IR ranges are approximate; confirm with the complete spectrum and chemical context.
"""

GROUPS = [
    (1680, 1750, "C=O (carbonyl)"),
    (3200, 3600, "O-H (hydroxyl; broad in many samples)"),
    (2850, 3000, "C-H (alkane)"),
    (2100, 2260, "C≡N / C≡C (triple bond region; distinguish using context)"),
    (2500, 3300, "O-H (carboxylic acid; very broad)"),
    (1500, 1600, "C=C (alkene/aromatic region)")
]

def main():
    print("IR FUNCTIONAL GROUP IDENTIFICATION")
    print("Enter one peak position in cm^-1.")
    try:
        peak = float(input("IR peak (cm^-1): "))
        if peak <= 0:
            raise ValueError("Peak value must be positive.")
        matches = [(low, high, name) for low, high, name in GROUPS if low <= peak <= high]
        if matches:
            print("Possible functional group(s):")
            for low, high, name in matches:
                print(f"- {name} ({low}-{high} cm^-1)")
            if peak == 1700:
                print("Assignment sample: 1700 cm^-1 corresponds to C=O.")
        else:
            print("No group in the included reference ranges matches this peak.")
            print("Use a fuller IR correlation chart to identify other groups.")
    except ValueError as error:
        print("Invalid input:", error)

if __name__ == "__main__":
    main()
