from fractions import Fraction

length = "length"
area = "area"
temprature = "temprature"
mass = "mass"
# Base unit for length is the meter
# Base unit for area is the square meter
# Base unit for time is the second
# Base unit for electric current is ampere
# Base unit for temperature is kelven
# Base unit for luminous intensity is candela
# Base unit for mass is kilogram
UNITS = {
    "smoot": {
        "dim": "length",
        "to_base": lambda x: x * 1.7018,
        "from_base": lambda x: x / 1.7018,
    },
    "beard second": {
        "dim": "length",
        "to_base": lambda x: x * 5e-9,
        "from_base": lambda x: x / 5e-9,
    },
    "inch": {
        "dim": "length",
        "to_base": lambda x: x / 39.3700787402,
        "from_base": lambda x: x * 39.3700787402,
    },
    "square meter": {
        "dim": "area",
        "to_base": lambda x: x * 1,
        "from_base": lambda x: x / 1,
    },
    "square kilometer": {
        "dim": "area",
        "to_base": lambda x: x * 1000,
        "from_base": lambda x: x * 0.001,
    },
    "quettameter": {
        "dim": length,
        "to_base": lambda x: x * 1e31,
        "from_base": lambda x: x / 1e31,
    },
    "ronnameter": {
        "dim": length,
        "to_base": lambda x: x * 1e28,
        "from_base": lambda x: x / 1e28,
    },
    "yottameter": {
        "dim": length,
        "to_base": lambda x: x * 1e25,
        "from_base": lambda x: x / 1e25,
    },
    "zettameter": {
        "dim": length,
        "to_base": lambda x: x * 1e22,
        "from_base": lambda x: x / 1e22,
    },
    "exameter": {
        "dim": "length",
        "to_base": lambda x: x * 1e19,
        "from_base": lambda x: x / 1e19,
    },
    "petameter": {
        "dim": "length",
        "to_base": lambda x: x * 1e16,
        "from_base": lambda x: x / 1e16,
    },
    "terameter": {
        "dim": "length",
        "to_base": lambda x: x * 1e13,
        "from_base": lambda x: x / 1e13,
    },
    "gigameter": {
        "dim": "length",
        "to_base": lambda x: x * 1e10,
        "from_base": lambda x: x / 1e10,
    },
    "megameter": {
        "dim": "length",
        "to_base": lambda x: x * 1e7,
        "from_base": lambda x: x / 1e7,
    },
    "kilometer": {
        "dim": "length",
        "to_base": lambda x: x * 1000,
        "from_base": lambda x: x / 1000,
    },
    "hectometer": {
        "dim": "length",
        "to_base": lambda x: x * 100,
        "from_base": lambda x: x / 100,
    },
    "dekameter": {
        "dim": "length",
        "to_base": lambda x: x * 10,
        "from_base": lambda x: x / 10,
    },
    "meter": {
        "dim": "length",
        "to_base": lambda x: x * 1,
        "from_base": lambda x: x / 1,
    },
    "decimeter": {
        "dim": "length",
        "to_base": lambda x: x * 0.1,
        "from_base": lambda x: x / 0.1,
    },
    "centimeter": {
        "dim": "length",
        "to_base": lambda x: x * 0.01,
        "from_base": lambda x: x / 0.01,
    },
    "milimeter": {
        "dim": "length",
        "to_base": lambda x: x * 0.001,
        "from_base": lambda x: x / 0.001,
    },
    "micrometer": {
        "dim": "length",
        "to_base": lambda x: x * 1e-7,
        "from_base": lambda x: x / 1e-7,
    },
    "nanometer": {
        "dim": length,
        "to_base": lambda x: x * 1e-10,
        "from_base": lambda x: x / 1e-10,
    },
    "picometer": {
        "dim": length,
        "to_base": lambda x: x * 1e-13,
        "from_base": lambda x: x / 1e-13,
    },
    "femtometer": {
        "dim": length,
        "to_base": lambda x: x * 1e-16,
        "from_base": lambda x: x / 1e-16,
    },
    "attometer": {
        "dim": length,
        "to_base": lambda x: x * 1e-19,
        "from_base": lambda x: x * 1e-19,
    },
    "zeptometer": {
        "dim": length,
        "to_base": lambda x: x * 1e-22,
        "from_base": lambda x: x / 1e-22,
    },
    "yoctometer": {
        "dim": length,
        "to_base": lambda x: x * 1e-25,
        "from_base": lambda x: x / 1e-25,
    },
    "rontometer": {
        "dim": length,
        "to_base": lambda x: x * 1e-28,
        "from_base": lambda x: x / 1e-28,
    },
    "quectometer": {
        "dim": length,
        "to_base": lambda x: x * 1e-31,
        "from_base": lambda x: x / 1e-31,
    },
    "mile": {
        "dim": length,
        "to_base": lambda x: x * 1609.344,
        "from_base": lambda x: x / 1609.344,
    },
    "yard": {
        "dim": length,
        "to_base": lambda x: x * 0.9144,
        "from_base": lambda x: x / 0.9144,
    },
    "break": {
        "dim": length,
        "to_base": lambda x: x * 1e31,
        "from_base": lambda x: x / 1e31,
    },
    "lightyear": {
        "dim": length,
        "to_base": lambda x: x * 9460730472580044,
        "from_base": lambda x: x / 9460730472580044,
    },
    "furlong": {
        "dim": length,
        "to_base": lambda x: x * 201.168,
        "from_base": lambda x: x / 201.168,
    },
    "chain": {
        "dim": length,
        "to_base": lambda x: x * 20.1168,
        "from_base": lambda x: x / 20.1168,
    },
    "x-unit": {
        "dim": length,
        "to_base": lambda x: x * 1.002079999e-13,
        "from_base": lambda x: x / 1.002079999e-13,
    },
    "handbreadth": {
        "dim": length,
        "to_base": lambda x: x * 0.0762,
        "from_base": lambda x: x / 0.0762,
    },
    "parsec": {
        "dim": length,
        "to_base": lambda x: x * 30856775812799588,
        "from_base": lambda x: x / 30856775812799588,
    },
    "township": {
        "dim": area,
        "to_base": lambda x: x * 93239571.972,
        "from_base": lambda x: x / 93239571.972,
    },
    "circular inch": {
        "dim": area,
        "to_base": lambda x: x * 0.0005067075,
        "from_base": lambda x: x / 0.0005067075,
    },
    "sabin": {
        "dim": area,
        "to_base": lambda x: x * 0.09290304,
        "from_base": lambda x: x / 0.09290304,
    },
    "varas castellanas cuad": {
        "dim": area,
        "to_base": lambda x: x * 0.698737,
        "from_base": lambda x: x / 0.698737,
    },
    "acre": {
        "dim": area,
        "to_base": lambda x: x * 4046.8564224,
        "from_base": lambda x: x / 4046.8564224,
    },
    "hectare": {
        "dim": area,
        "to_base": lambda x: x * 10000,
        "from_base": lambda x: x / 10000,
    },
    "barn": {
        "dim": area,
        "to_base": lambda x: x * 1e-28,
        "from_base": lambda x: x / 1e-28,
    },
    "rood": {
        "dim": area,
        "to_base": lambda x: x * 1011.7141056,
        "from_base": lambda x: x / 1011.7141056,
    },
    "arpent": {
        "dim": area,
        "to_base": lambda x: x * 3418.8929237,
        "from_base": lambda x: x / 3418.8929237,
    },
    "plaza": {
        "dim": area,
        "to_base": lambda x: x * 6400,
        "from_base": lambda x: x / 6400,
    },
    "cuerda": {
        "dim": area,
        "to_base": lambda x: x * 3930.395625,
        "from_base": lambda x: x / 3930.395625,
    },
    "section": {
        "dim": area,
        "to_base": lambda x: x * 2589988.1103,
        "from_base": lambda x: x / 2589988.1103,
    },
    "foot": {
        "dim": length,
        "to_base": lambda x: x * 0.3048,
        "from_base": lambda x: x / 0.3048,
    },
    "kelvin": {
        "dim": temprature,
        "to_base": lambda x: x * 1,
        "from_base": lambda x: x / 1,
    },
    "celcius": {
        "dim": temprature,
        "to_base": lambda x: x + 273.15,
        "from_base": lambda x: x - 273.15,
    },
    "fahrenheit": {
        "dim": temprature,
        "to_base": lambda x: Fraction(5, 9) * (x + 459.67),
        "from_base": lambda x: Fraction(9, 5) * x - 459.67,
    },
    "rankine": {
        "dim": temprature,
        "to_base": lambda x: x * 0.5555555556,
        "from_base": lambda x: x / 0.5555555556,
    },
    "réaumer": {
        "dim": temprature,
        "to_base": lambda x: (Fraction(5, 4) * x) + 273.15,
        "from_base": lambda x: Fraction(5, 4) / (x - 273.15),
    },
    "triple point of water": {
        "dim": temprature,
        "to_base": lambda x: x * 273.16,
        "from_base": lambda x: x / 273.16,
    },
    "rømer": {
    "dim": temprature,
    "to_base": lambda x: ((x - 7.5) * 1.9047619) + 273.15,
    "from_base": lambda x: ((x - 273.15) / 1.9047619) + 7.5
    },
    "delisle": {
        "dim": temprature,
        "to_base": lambda x: ((x - 150) / -1.49999999) + 273.15,
        "from_base": lambda x: ((x - 273.15) /  -0.66666667) + 150
        },
    "kilogram": {
        "dim": mass,
        "to_base": lambda x: x * 1,
        "from_base": lambda x: x / 1
        },
    "pound": {
        "dim": mass,
        "to_base": lambda x: x * 0.45359237,
        "from_base": lambda x: x * 2.2046226218
        },
    "gram": {
        "dim": mass,
        "to_base": lambda x: x * 0.001,
        "from_base": lambda x: x / 0.001
        },
    "milligram": {
        "dim": mass,
        "to_base": lambda x: x * 1e-6,
        "from_base": lambda x: x / 1e-6
    },
    "atomic mass unit": {
        "dim": mass,
        "to_base": lambda x: x * 1.6605402E-27,
        "from_base":lambda x: x * 6.0221366516752E+26,
    },
    "carat": {
        "dim": mass,
        "to_base": lambda x: x * 5000,
        "from_base": lambda x: x * 0.0002
    },
    "slug": {
        "dim": mass,
        "to_base": lambda x: x * 0.0685217659,
        "from_base": lambda x: x * 14.5939029372
    },
    "dalton": {
        "dim": mass,
        "to_base": lambda x: x * 6.02217364335E+26,
        "from_base": lambda x: x * 1.6605300000013E-27
    },
    "metric ton": {
        "dim": mass,
        "to_base": lambda x: x * 0.001,
        "from_base": lambda x: x * 1000
    },
    "long ton": {
        "dim": mass,
        "to_base": lambda x: x * 0.0009842065,
        "from_base": lambda x: x * 1016.0469088
    },
    "US ton": {
        "dim": mass,
        "to_base": lambda x: x * 0.0011023113,
        "from_base": lambda x: x * 907.18474
    },
    "Nimitz-class aircraft carrier": {
        "dim": mass,
        "to_base": lambda x: x * 98.42065,
        "from_base": lambda x: x * 99999.99719458671
    }
    
}

ERRORS = {
    frozenset({"length", "area"}): "Area can't be converted to length.",
    frozenset(
        {"length", "time"}
    ): "Length and time are different things, unless you're a beard.",
    frozenset(
        {"power", "energy"}
    ): "Power is energy per time. You can't convert them without knowing how long.",
}


def convert(x, src, dst):
    s, d = UNITS[src], UNITS[dst]
    if s["dim"] != d["dim"]:
        return ERRORS.get(frozenset({s["dim"], d["dim"]}), "These can't be converted.")
    return d["from_base"](s["to_base"](x))
