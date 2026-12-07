import math
import tkinter as tk
from mendeleev import element

periodic_table = {
    "Hydrogen": "H",
    "Helium": "He",
    "Lithium": "Li",
    "Beryllium": "Be",
    "Boron": "B",
    "Carbon": "C",
    "Nitrogen": "N",
    "Oxygen": "O",
    "Fluorine": "F",
    "Neon": "Ne",
    "Sodium": "Na",
    "Magnesium": "Mg",
    "Aluminum": "Al",
    "Silicon": "Si",
    "Phosphorus": "P",
    "Sulfur": "S",
    "Chlorine": "Cl",
    "Argon": "Ar",
    "Potassium": "K",
    "Calcium": "Ca",
    "Scandium": "Sc",
    "Titanium": "Ti",
    "Vanadium": "V",
    "Chromium": "Cr",
    "Manganese": "Mn",
    "Iron": "Fe",
    "Cobalt": "Co",
    "Nickel": "Ni",
    "Copper": "Cu",
    "Zinc": "Zn",
    "Gallium": "Ga",
    "Germanium": "Ge",
    "Arsenic": "As",
    "Selenium": "Se",
    "Bromine": "Br",
    "Krypton": "Kr",
    "Rubidium": "Rb",
    "Strontium": "Sr",
    "Yttrium": "Y",
    "Zirconium": "Zr",
    "Niobium": "Nb",
    "Molybdenum": "Mo",
    "Technetium": "Tc",
    "Ruthenium": "Ru",
    "Rhodium": "Rh",
    "Palladium": "Pd",
    "Silver": "Ag",
    "Cadmium": "Cd",
    "Indium": "In",
    "Tin": "Sn",
    "Antimony": "Sb",
    "Tellurium": "Te",
    "Iodine": "I",
    "Xenon": "Xe",
    "Cesium": "Cs",
    "Barium": "Ba",
    "Lanthanum": "La",
    "Cerium": "Ce",
    "Praseodymium": "Pr",
    "Neodymium": "Nd",
    "Promethium": "Pm",
    "Samarium": "Sm",
    "Europium": "Eu",
    "Gadolinium": "Gd",
    "Terbium": "Tb",
    "Dysprosium": "Dy",
    "Holmium": "Ho",
    "Erbium": "Er",
    "Thulium": "Tm",
    "Ytterbium": "Yb",
    "Lutetium": "Lu",
    "Hafnium": "Hf",
    "Tantalum": "Ta",
    "Tungsten": "W",
    "Rhenium": "Re",
    "Osmium": "Os",
    "Iridium": "Ir",
    "Platinum": "Pt",
    "Gold": "Au",
    "Mercury": "Hg",
    "Thallium": "Tl",
    "Lead": "Pb",
    "Bismuth": "Bi",
    "Polonium": "Po",
    "Astatine": "At",
    "Radon": "Rn",
    "Francium": "Fr",
    "Radium": "Ra",
    "Actinium": "Ac",
    "Thorium": "Th",
    "Protactinium": "Pa",
    "Uranium": "U",
    "Neptunium": "Np",
    "Plutonium": "Pu",
    "Americium": "Am",
    "Curium": "Cm",
    "Berkelium": "Bk",
    "Californium": "Cf",
    "Einsteinium": "Es",
    "Fermium": "Fm",
    "Mendelevium": "Md",
    "Nobelium": "No",
    "Lawrencium": "Lr",
    "Rutherfordium": "Rf",
    "Dubnium": "Db",
    "Seaborgium": "Sg",
    "Bohrium": "Bh",
    "Hassium": "Hs",
    "Meitnerium": "Mt",
    "Darmstadtium": "Ds",
    "Roentgenium": "Rg",
    "Copernicium": "Cn",
    "Nihonium": "Nh",
    "Flerovium": "Fl",
    "Moscovium": "Mc",
    "Livermorium": "Lv",
    "Tennessine": "Ts",
    "Oganesson": "Og",
}

class App():
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Information about elements")
        self.root.geometry("405x500")
        self.root.update_idletasks()
        self.root.geometry(
            f"+{(self.root.winfo_screenwidth() - 405) // 2}"
            f"+{(self.root.winfo_screenheight() - 500) // 2}"
        )

        self.main_name = tk.Label(self.root, text="Information about elements", wraplength=200, font=("Helvetica", 20, "bold"))
        self.main_name.place(x=103, y=20, width=200, height=120)

        self.space_for_elemement_name = tk.Entry(self.root)
        self.space_for_elemement_name.place(x=175, y=159, width=110, height=23)

        self.hint = tk.Label(self.root, text="enter element's name or symbol:", wraplength=160, font=("Helvetica", 10, "bold"))
        self.hint.place(x=10, y=150, width=160, height=40)

        self.info = tk.Label(self.root, text="Information:", font=("Helvetica", 15, "bold"))
        self.info.place(x=143, y=220, width=120, height=30)

        self.symbol = tk.Label(self.root, text="Symbol:", font=("Helvetica", 10, "bold"))
        self.symbol.place(x=20, y=260, width=90, height=26)

        self.name = tk.Label(self.root, text="Name:", font=("Helvetica", 10, "bold"))
        self.name.place(x=20, y=286, width=90, height=26)

        self.atomic_number = tk.Label(self.root, text="Atomic number:", wraplength=90, font=("Helvetica", 10, "bold"))
        self.atomic_number.place(x=20, y=312, width=90, height=26)

        self.elektronegativity = tk.Label(self.root, text="Electronegativity(Pauling):", font=("Helvetica", 9, "bold"))
        self.elektronegativity.place(x=30, y=338, width=200, height=40)

        self.atomic_weight = tk.Label(self.root, text="Atomic weight:", font=("Helvetica", 10, "bold"))
        self.atomic_weight.place(x=30, y=378, width=90, height=26)

        self.label10 = tk.Label(self.root, text="None")
        self.label10.place(x=110, y=260, width=90, height=26)

        self.label11 = tk.Label(self.root, text="None")
        self.label11.place(x=113, y=286, width=90, height=26)

        self.label12 = tk.Label(self.root, text="None")
        self.label12.place(x=110, y=312, width=90, height=26)

        self.label13 = tk.Label(self.root, text="None")
        self.label13.place(x=230, y=345, width=90, height=26)

        self.label14 = tk.Label(self.root, text="None")
        self.label14.place(x=125, y=378, width=90, height=26)

        self.Confirm_button = tk.Button(self.root, text="Confirm", command=self.info_about_element)
        self.Confirm_button.place(x=300, y=154, width=96, height=32)
        self.element = None
    def info_about_element(self):
        self.element = self.space_for_elemement_name.get().capitalize().strip()
        if len(self.element) <= 2:
            for key, value in periodic_table.items():
                if value == self.element:
                    self.elemsymbol = value
                    self.element = element(self.element)
        else:
            self.element.capitalize()
            for key, value in periodic_table.items():
                if key == self.element:
                    self.elemsymbol = value
                    self.element = element(self.elemsymbol)
            

        try:
            self.label10.config(text=f"{self.element.symbol}")
            self.label11.config(text=f"{self.element.name}")
            self.label12.config(text=f"{self.element.atomic_number}")
            self.label13.config(text=f"{self.element.en_pauling}")
            self.label14.config(text=f"{math.ceil(self.element.atomic_weight)} u")
        except (NameError, AttributeError):
            self.label10.config(text="None")
            self.label11.config(text="None")
            self.label12.config(text="None")
            self.label13.config(text="None")
            self.label14.config(text="None")

def main():
    app = App()
if __name__ == '__main__':
    main()
