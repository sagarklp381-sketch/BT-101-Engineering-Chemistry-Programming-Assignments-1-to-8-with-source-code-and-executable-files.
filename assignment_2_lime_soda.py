"""
BT-101 Assignment 2: Lime-Soda Water Softening Calculator
Input concentrations are expressed as mg/L (ppm) as CaCO3.
The calculation uses the conventional theoretical factors:
Ca(OH)2 = 74/100 and Na2CO3 = 106/100.
"""

def main():
    print("LIME-SODA PROCESS CALCULATOR")
    print("Enter hardness concentrations in mg/L as CaCO3.")
    try:
        volume_l = float(input("Volume of water to be treated (L): "))
        ca_temp = float(input("Calcium temporary hardness: "))
        mg_temp = float(input("Magnesium temporary hardness: "))
        ca_perm = float(input("Calcium permanent hardness: "))
        mg_perm = float(input("Magnesium permanent hardness: "))
        values = [volume_l, ca_temp, mg_temp, ca_perm, mg_perm]
        if volume_l <= 0 or any(x < 0 for x in values[1:]):
            raise ValueError("Volume must be positive and hardness values cannot be negative.")

        # Theoretical requirements, expressed as pure Ca(OH)2 and Na2CO3.
        lime_mg_l = 0.74 * (ca_temp + 2 * mg_temp + 2 * mg_perm)
        soda_mg_l = 1.06 * (ca_perm + mg_perm)
        lime_total_g = lime_mg_l * volume_l / 1000
        soda_total_g = soda_mg_l * volume_l / 1000

        print("\nTHEORETICAL CHEMICAL REQUIREMENTS")
        print(f"Lime as Ca(OH)2: {lime_mg_l:.2f} mg/L")
        print(f"Total lime required: {lime_total_g:.2f} g")
        print(f"Soda ash as Na2CO3: {soda_mg_l:.2f} mg/L")
        print(f"Total soda required: {soda_total_g:.2f} g")
        print("\nNote: Results assume hardness values are expressed as CaCO3 and")
        print("exclude purity corrections, excess chemical dose and other impurities.")

    except ValueError as error:
        print("Invalid input:", error)

def explain_methods():
    methods = {
        "1": ("Lime-Soda process",
              "Lime [Ca(OH)2] and soda ash [Na2CO3] convert dissolved calcium and magnesium salts into precipitates.",
              "Economical for large volumes; can reduce alkalinity and some dissolved impurities."),
        "2": ("Zeolite process",
              "Sodium zeolite exchanges Na+ ions for Ca2+ and Mg2+ ions in hard water.",
              "Simple operation, compact plant and easy regeneration with concentrated NaCl."),
        "3": ("Ion Exchange process",
              "Cation and anion exchange resins replace dissolved ions with H+ and OH-; these combine to form water.",
              "Produces very low-hardness/deionized water and removes both cations and anions.")
    }
    while True:
        print("\nWATER-SOFTENING METHODS")
        for key, (name, _, _) in methods.items():
            print(f"{key}. {name}")
        print("0. Return")
        choice = input("Choose a method: ").strip()
        if choice == "0":
            break
        if choice in methods:
            name, principle, advantages = methods[choice]
            print(f"\n{name}\nWorking principle: {principle}\nMajor advantages: {advantages}")
        else:
            print("Please select 0, 1, 2 or 3.")

if __name__ == "__main__":
    main()
    explain_methods()
