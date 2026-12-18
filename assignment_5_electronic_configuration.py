"""
BT-101 Assignment 5: Electronic Configuration and Periodic Properties
Aufbau filling order with common ground-state exceptions for selected elements.
The database option displays the first 20 elements as requested.
"""

ELEMENTS = [
    ("Hydrogen","H"),("Helium","He"),("Lithium","Li"),("Beryllium","Be"),
    ("Boron","B"),("Carbon","C"),("Nitrogen","N"),("Oxygen","O"),
    ("Fluorine","F"),("Neon","Ne"),("Sodium","Na"),("Magnesium","Mg"),
    ("Aluminium","Al"),("Silicon","Si"),("Phosphorus","P"),("Sulfur","S"),
    ("Chlorine","Cl"),("Argon","Ar"),("Potassium","K"),("Calcium","Ca"),
    ("Scandium","Sc"),("Titanium","Ti"),("Vanadium","V"),("Chromium","Cr"),
    ("Manganese","Mn"),("Iron","Fe"),("Cobalt","Co"),("Nickel","Ni"),
    ("Copper","Cu"),("Zinc","Zn"),("Gallium","Ga"),("Germanium","Ge"),
    ("Arsenic","As"),("Selenium","Se"),("Bromine","Br"),("Krypton","Kr"),
    ("Rubidium","Rb"),("Strontium","Sr"),("Yttrium","Y"),("Zirconium","Zr"),
    ("Niobium","Nb"),("Molybdenum","Mo"),("Technetium","Tc"),("Ruthenium","Ru"),
    ("Rhodium","Rh"),("Palladium","Pd"),("Silver","Ag"),("Cadmium","Cd"),
    ("Indium","In"),("Tin","Sn"),("Antimony","Sb"),("Tellurium","Te"),
    ("Iodine","I"),("Xenon","Xe"),("Cesium","Cs"),("Barium","Ba"),
    ("Lanthanum","La"),("Cerium","Ce"),("Praseodymium","Pr"),("Neodymium","Nd"),
    ("Promethium","Pm"),("Samarium","Sm"),("Europium","Eu"),("Gadolinium","Gd"),
    ("Terbium","Tb"),("Dysprosium","Dy"),("Holmium","Ho"),("Erbium","Er"),
    ("Thulium","Tm"),("Ytterbium","Yb"),("Lutetium","Lu"),("Hafnium","Hf"),
    ("Tantalum","Ta"),("Tungsten","W"),("Rhenium","Re"),("Osmium","Os"),
    ("Iridium","Ir"),("Platinum","Pt"),("Gold","Au"),("Mercury","Hg"),
    ("Thallium","Tl"),("Lead","Pb"),("Bismuth","Bi"),("Polonium","Po"),
    ("Astatine","At"),("Radon","Rn"),("Francium","Fr"),("Radium","Ra"),
    ("Actinium","Ac"),("Thorium","Th"),("Protactinium","Pa"),("Uranium","U"),
    ("Neptunium","Np"),("Plutonium","Pu"),("Americium","Am"),("Curium","Cm"),
    ("Berkelium","Bk"),("Californium","Cf"),("Einsteinium","Es"),("Fermium","Fm"),
    ("Mendelevium","Md"),("Nobelium","No"),("Lawrencium","Lr"),("Rutherfordium","Rf"),
    ("Dubnium","Db"),("Seaborgium","Sg"),("Bohrium","Bh"),("Hassium","Hs"),
    ("Meitnerium","Mt"),("Darmstadtium","Ds"),("Roentgenium","Rg"),("Copernicium","Cn"),
    ("Nihonium","Nh"),("Flerovium","Fl"),("Moscovium","Mc"),("Livermorium","Lv"),
    ("Tennessine","Ts"),("Oganesson","Og")
]
ORDER = [(1,"s",2),(2,"s",2),(2,"p",6),(3,"s",2),(3,"p",6),
         (4,"s",2),(3,"d",10),(4,"p",6),(5,"s",2),(4,"d",10),
         (5,"p",6),(6,"s",2),(4,"f",14),(5,"d",10),(6,"p",6),
         (7,"s",2),(5,"f",14),(6,"d",10),(7,"p",6)]
EXCEPTIONS = {
    24: [(1,"s",2),(2,"s",2),(2,"p",6),(3,"s",2),(3,"p",6),(4,"s",1),(3,"d",5)],
    29: [(1,"s",2),(2,"s",2),(2,"p",6),(3,"s",2),(3,"p",6),(4,"s",1),(3,"d",10)],
    41: [(1,"s",2),(2,"s",2),(2,"p",6),(3,"s",2),(3,"p",6),(4,"s",2),(3,"d",10),(4,"p",6),(5,"s",1),(4,"d",4)],
    42: [(1,"s",2),(2,"s",2),(2,"p",6),(3,"s",2),(3,"p",6),(4,"s",2),(3,"d",10),(4,"p",6),(5,"s",1),(4,"d",5)],
    46: [(1,"s",2),(2,"s",2),(2,"p",6),(3,"s",2),(3,"p",6),(4,"s",2),(3,"d",10),(4,"p",6),(4,"d",10)],
    47: [(1,"s",2),(2,"s",2),(2,"p",6),(3,"s",2),(3,"p",6),(4,"s",2),(3,"d",10),(4,"p",6),(5,"s",1),(4,"d",10)],
    78: [(1,"s",2),(2,"s",2),(2,"p",6),(3,"s",2),(3,"p",6),(4,"s",2),(3,"d",10),(4,"p",6),(5,"s",2),(4,"d",10),(5,"p",6),(6,"s",1),(4,"f",14),(5,"d",9)],
    79: [(1,"s",2),(2,"s",2),(2,"p",6),(3,"s",2),(3,"p",6),(4,"s",2),(3,"d",10),(4,"p",6),(5,"s",2),(4,"d",10),(5,"p",6),(6,"s",1),(4,"f",14),(5,"d",10)]
}

def configuration(z):
    if z in EXCEPTIONS:
        parts = EXCEPTIONS[z]
    else:
        remaining, parts = z, []
        for n, sub, capacity in ORDER:
            if remaining <= 0:
                break
            count = min(remaining, capacity)
            parts.append((n, sub, count))
            remaining -= count
    return " ".join(f"{n}{sub}{count if count > 1 else ''}" for n, sub, count in parts)

def main():
    while True:
        print("\nELECTRONIC CONFIGURATION CALCULATOR")
        print("1. Element details (atomic number 1-118)")
        print("2. First 20 elements database")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            break
        if choice == "1":
            try:
                z = int(input("Enter atomic number (1-118): "))
                if not 1 <= z <= 118:
                    raise ValueError("Atomic number must be from 1 to 118.")
                name, symbol = ELEMENTS[z-1]
                conf = configuration(z)
                period = max(int(part[0]) for part in conf.split())
                import re
                last = conf.split()[-1]
                block = re.match(r"\\d+([spdf])", last).group(1)
                # For main-group elements, outer-shell electrons are the valence count.
                outer = [int(p[0]) for p in conf.split() if p[0].isdigit()]
                max_shell = max(outer)
                valence = sum(int(p[2:] or "1") for p in conf.split() if int(p[0]) == max_shell)
                if z <= 2 or block in ("s", "p"):
                    kind = "Representative element"
                elif block == "f":
                    kind = "Inner-transition element"
                else:
                    kind = "Transition element"
                print(f"\n{name} ({symbol}), Z = {z}")
                print("Electronic configuration:", conf)
                print(f"Period: {period}; Block: {block}-block")
                print("Valence electrons (outermost shell):", valence)
                print("Classification:", kind)
                if z > 20:
                    print("Note: valence-electron interpretation for transition elements can vary.")
            except ValueError as error:
                print("Invalid input:", error)
        elif choice == "2":
            print("\nFIRST 20 ELEMENTS")
            for z, (name, symbol) in enumerate(ELEMENTS[:20], 1):
                conf = configuration(z)
                shell = max(int(p[0]) for p in conf.split())
                valence = sum(int(p[2:] or "1") for p in conf.split() if int(p[0]) == shell)
                print(f"{z:>2}. {name:<12} {symbol:<2} {conf:<24} Valence electrons: {valence}")
        else:
            print("Please choose 0, 1 or 2.")

if __name__ == "__main__":
    main()
