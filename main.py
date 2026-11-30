from tkinter import *
from tkinter import ttk
from convert import convert
import os, sys

base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))

root = Tk(className="DragonUNITS")
root.title("Dragon UNITS")

root.tk.call("source", os.path.join(base, "themes", "awthemes-10.4.0", "awdark.tcl"))
root.tk.call("source", os.path.join(base, "themes", "awthemes-10.4.0", "awlight.tcl"))

root.option_add("*tearOff", FALSE)
root.tk.call("tk", "windowingsystem")
print("windowing system: " + root.tk.call("tk", "windowingsystem"))


mainframe = ttk.Frame(root, padding=(3, 3, 12, 12))
mainframe.grid(column=0, row=0, sticky=(N, W, S, E))

# win = Toplevel(mainframe)
# menubar = Menu(win)
# win["menu"] = menubar


def gconvert():
    print("-------")
    x = amount.get()
    print(x)
    src = unit1.get()
    print(src)
    dst = unit2.get()
    print(dst)
    try:
        value = float(amount.get())
    except ValueError:
        result.config(text="That's not a number. Even beard-seconds need numbers. =P")
        return
    print(repr(value), type(value))
    result1 = convert(value, unit1.get(), unit2.get())
    print(result1)
    result.config(text=result1)


UNITS = {
    "0": ("smoot"),
    "1": ("beard second"),
    "2": ("inch"),
    "3": ("foot"),
    "4": ("quettameter"),
    "5": ("ronnameter"),
    "6": ("yottameter"),
    "7": ("zettameter"),
    "8": ("exameter"),
    "9": ("petameter"),
    "10": ("terameter"),
    "11": ("gigameter"),
    "12": ("megameter"),
    "13": ("kilometer"),
    "14": ("hectometer"),
    "15": ("dekameter"),
    "16": ("meter"),
    "17": ("decimeter"),
    "18": ("centameter"),
    "19": ("milimeter"),
    "20": ("micrometer"),
    "21": ("nanometer"),
    "22": ("picometer"),
    "23": ("femtometer"),
    "24": ("attometer"),
    "25": ("zeptometer"),
    "26": ("yoctometer"),
    "27": ("rontometer"),
    "28": ("quectometer"),
    "29": ("mile"),
    "30": ("yard"),
    "31": ("break"),
    "32": ("lightyear"),
    "33": ("furlong"),
    "34": ("chain"),
    "35": ("x-unit"),
    "36": ("handbreadth"),
    "37": ("parsec"),
    "38": ("square meter"),
    "39": ("square kilometer"),
    "40": ("township"),
    "41": ("circular inch"),
    "42": ("sabin"),
    "43": ("varas castellanas cuad"),
    "44": ("acre"),
    "45": ("hectare"),
    "46": ("barn"),
    "47": ("rood"),
    "48": ("arpent"),
    "49": ("plaza"),
    "50": ("cuerda"),
    "51": ("section"),
    "52": ("kelvin"),
    "53": ("celcius"),
    "54": ("fahrenheit"),
    "55": ("rankine"),
    "56": ("réaumer"),
    "57": ("triple point of water"),
    "58": ("rømer"),
    "59": ("delisle"),
    "60": ("kilogram"),
    "61": ("gram"),
    "62": ("milligram"),
    "63": ("pound"),
    "64": ("atomic mass unit"),
    "65": ("carat"),
    "66": ("slug"),
    "67": ("dalton"),
    "68": ("metric ton"),
    "69": ("long ton"),
    "70": ("US ton"),
    "71": ("Nimitz-class aircraft carrier"),
    "72": ("wheel of chedder cheese"),
    "73": ("2017 Toyota Corolla LE"),
    "74": ("pennyweight"),
    "75": ("talent"),
    "76": ("planck mass"),
    "77": ("electron mass"),
    "78": ("neutron mass"),
    "79": ("proton mass"),
    "80": ("Earth mass"),
    "81": ("sun mass"),
    "82": ("hard-boiled egg"),
    "83": ("saturn v rocket"),
    "84": ("Honda Civic EG4 VTI"),
    "85": ("Samsung RS57DG400EM9EU fridge"),
    "86": ("kilobyte"),
    "87": ("kibibyte"),
    "88": ("megabyte"),
    "89": ("mebibyte"),
    "90": ("gigabyte"),
    "91": ("gibibyte"),
    "92": ("terabyte"),
    "93": ("tebibyte"),
    "94": ("zip 100"),
    "95": ("zip 250"),
    "96": ("bit"),
    "97": ("nibble"),
    "98": ("character"),
    "99": ("word"),
    "100": ("MAPM-word"),
    "101": ("Quadruple-word"),
    "102": ("block"),
    "103": ("CD (74 minute)"),
    "104": ("CD (80 minute)"),
    "105": ("DVD 1l 1s"),
    "106": ("DVD 1l 2s"),
    "107": ("DVD 2l 1s"),
    "108": ("DVD 2l 2s"),
    "109": ("floppy disk (3.5, DD)"),
    "110": ("floppy Disk (3.5, HD)"),
    "111": ("floppy disk (3.5, ED)"),
    "112": ("floppy disk (5.25, DD)"),
    "113": ("floppy disk (5.25, HD)")
}

posUNITS = {name for name in UNITS.values()}


def on_convert():
    try:
        value = float(amount.get())
    except ValueError:
        result.config(text="That's not a number. Even beard-seconds need numbers.")
        return
    result


unitframe = ttk.Frame(mainframe, padding=(3, 3, 12, 12))
unitframe.grid(column=0, row=0, sticky=(N, E, S, W))

amount = ttk.Entry(unitframe, width=20)
amount.grid(column=0, row=1, sticky=(W, E))

unit1label = ttk.Label(unitframe, text="Unit to convert from")
unit1label.grid(column=1, row=0, sticky=(W, E))

unit1 = ttk.Combobox(
    unitframe, state="readonly", width=30, values=[name for name in UNITS.values()]
)
unit1.grid(column=1, row=1, sticky=(W, E))

unit2label = ttk.Label(unitframe, text="Unit to convert to")
unit2label.grid(column=2, row=0, sticky=(W, E))

unit2 = ttk.Combobox(
    unitframe, state="readonly", width=30, values=[name for name in UNITS.values()]
)
unit2.grid(column=2, row=1, sticky=(W, E))

convertbutton = ttk.Button(unitframe, text="convert", command=gconvert)
convertbutton.grid(column=3, row=1, sticky=(W, E))

result = ttk.Label(unitframe, text="")
result.grid(column=0, row=2, sticky=(W, E))


SI_PREFIXES = {
    "quetta": 30,
    "ronna": 27,
    "yotta": 24,
    "zetta": 21,
    "exa": 18,
    "peta": 15,
    "tera": 12,
    "giga": 9,
    "mega": 6,
    "kilo": 3,
    "hecto": 2,
    "deca": 1,
    "deci": -1,
    "centi": -2,
    "milli": -3,
    "micro": -6,
    "nano": -9,
    "pico": -12,
    "femto": -15,
    "atto": -18,
    "zepto": -21,
    "yocto": -24,
    "ronto": -27,
    "quecto": -30,
}

tableframe = ttk.Frame(mainframe, padding=(3, 3, 12, 12))
tableframe.grid(column=0, row=1)


def build_prefix_table(parent):
    table = ttk.Treeview(
        parent, columns=("prefix", "multiplier"), show="headings", height=12
    )
    table.heading("prefix", text="Prefix")
    table.heading("multiplier", text="Multiply base unit by")
    for name, exp in SI_PREFIXES.items():
        table.insert("", "end", values=(name, f"1e{exp}"))
    scroll = ttk.Scrollbar(parent, orient="vertical", command=table.yview)
    table.configure(yscrollcommand=scroll.set)
    table.grid(row=0, column=0)
    scroll.grid(row=0, column=1, sticky="ns")


notes = ttk.Frame(mainframe, padding=(3, 3, 12, 12))
notes.grid(column=0, row=2, sticky=(N, W, S, E))

note = ttk.Label(
    notes,
    text="For anyone wondering this converter is not designed with convinece in mind",
)
note.grid(column=0, row=0)

s = ttk.Style()


def apply_theme():
    s.theme_use(theme.get())


theme = StringVar(value="awdark")

# menu_theme = Menu(menubar)
# menubar.add_cascade(menu=menu_theme, label="Theme")

# menu_theme.add_radiobutton(
#     label="Dark", variable=theme, value="awdark", command=apply_theme
# )
# menu_theme.add_radiobutton(
#     label="Light", variable=theme, value="awlight", command=apply_theme
# )


themesel = ttk.Frame(mainframe, padding=(3, 3, 12, 12))
themesel.grid(column=0, row=3, sticky=(N, W, E, S))
dark = ttk.Radiobutton(
    themesel, text="Dark", variable=theme, value="awdark", command=apply_theme
)
dark.grid(column=1, row=0)
light = ttk.Radiobutton(
    themesel, text="Light", variable=theme, value="awlight", command=apply_theme
)
light.grid(column=1, row=1)

apply_theme()
build_prefix_table(tableframe)

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
root.mainloop()
