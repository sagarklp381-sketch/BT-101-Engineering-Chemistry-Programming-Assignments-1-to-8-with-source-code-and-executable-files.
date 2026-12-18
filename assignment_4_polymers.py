"""
BT-101 Assignment 4: Polymer Classification and Identification
"""

POLYMERS = {
    "pvc": ("Polyvinyl chloride", "Thermoplastic", "Vinyl chloride",
            "Tough, chemically resistant, good electrical insulation; can be rigid or flexible.",
            "Pipes, cable insulation, flooring, profiles."),
    "pmma": ("Polymethyl methacrylate (acrylic)", "Thermoplastic", "Methyl methacrylate",
             "Transparent, lightweight, weather-resistant and rigid.",
             "Lenses, signs, aircraft windows, protective screens."),
    "teflon": ("PTFE (Teflon)", "Thermoplastic", "Tetrafluoroethylene",
               "Excellent chemical resistance, low friction and high thermal stability.",
               "Non-stick coatings, seals, gaskets, chemical linings."),
    "nylon-6": ("Nylon-6", "Thermoplastic", "Caprolactam",
                "Strong, tough, abrasion-resistant and wear-resistant.",
                "Textile fibres, gears, bearings, engineering components."),
    "nylon-6,6": ("Nylon-6,6", "Thermoplastic", "Hexamethylenediamine and adipic acid",
                  "High strength, toughness, abrasion resistance and thermal resistance.",
                  "Tyre cords, textiles, gears, electrical parts."),
    "polyester": ("Polyester (e.g. PET)", "Thermoplastic", "Ethylene glycol and terephthalic acid (PET)",
                  "Strong, dimensionally stable, crease-resistant and chemically resistant.",
                  "Fibres, films, bottles and packaging."),
    "phenol-formaldehyde": ("Phenol-formaldehyde resin (Bakelite)", "Thermosetting",
                            "Phenol and formaldehyde",
                            "Hard, rigid, heat-resistant and good electrical insulator.",
                            "Electrical switches, handles, laminates and moulded parts."),
    "urea-formaldehyde": ("Urea-formaldehyde resin", "Thermosetting",
                          "Urea and formaldehyde",
                          "Hard, rigid, good surface finish and good electrical insulation.",
                          "Plywood adhesive, particle board, electrical fittings."),
    "buna-n": ("Buna-N (NBR)", "Elastomer", "1,3-butadiene and acrylonitrile",
               "Oil- and fuel-resistant, flexible and abrasion-resistant.",
               "Fuel hoses, seals, gaskets and gloves."),
    "buna-s": ("Buna-S (SBR)", "Elastomer", "1,3-butadiene and styrene",
               "Good abrasion resistance, toughness and ageing properties.",
               "Tyres, footwear soles, conveyor belts.")
}

BIODEGRADABLE = {
    "pla": ("Polylactic acid (PLA)", "Lactic acid / lactide", "Compostable under suitable industrial conditions; packaging and 3D printing."),
    "pha": ("Polyhydroxyalkanoates (PHA)", "Produced by microorganisms from carbon sources", "Biodegradable polyester; packaging and biomedical uses."),
    "pga": ("Polyglycolic acid (PGA)", "Glycolic acid / glycolide", "Biodegradable; absorbable surgical sutures.")
}

def main():
    while True:
        print("\nPOLYMER IDENTIFICATION SYSTEM")
        print("1. Identify a listed polymer")
        print("2. Biodegradable polymers")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            break
        if choice == "1":
            print("Available:", ", ".join(POLYMERS.keys()))
            key = input("Enter polymer name (e.g. PVC, Nylon-6): ").strip().lower()
            if key in POLYMERS:
                name, kind, monomer, properties, uses = POLYMERS[key]
                print(f"\n{name}\nClass: {kind}\nMonomer(s): {monomer}")
                print("Properties:", properties)
                print("Applications:", uses)
            else:
                print("Polymer not found in the included list.")
        elif choice == "2":
            print("\nBIODEGRADABLE POLYMERS")
            for name, monomer, uses in BIODEGRADABLE.values():
                print(f"\n{name}\nMonomer/source: {monomer}\nProperties/uses: {uses}")
        else:
            print("Please choose 0, 1 or 2.")

if __name__ == "__main__":
    main()
