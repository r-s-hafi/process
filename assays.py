import numpy as np
from prices import prices
from units import fcc

CUTS = {
    "lpg": 90, "virgin_lsr": 180, "virgin_heavy": 380, "kero": 480,
    "atmospheric_light_gas_oil": 610, "atmospheric_heavy_gas_oil": 700,
    "vacuum_light_gas_oil": 850, "vacuum_heavy_gas_oil": 1000
}

class Crude:
    def __init__(self, name: str, api: float, sulfur_wt: float, dist: dict[int, float]):
        self.name = name
        self.api = api
        self.sulfur_wt = sulfur_wt
        self.dist = dist
    
    def cut_yield(self, temp_high: float, temp_low: float) -> float:
        temps = list(self.dist.values())
        vols = list(self.dist.keys())
        return float(np.interp(temp_high, temps, vols) - np.interp(temp_low, temps, vols))

light_sweet = Crude(
    name = "Light Sweet",
    api = 39.0,
    sulfur_wt = 0.0035,
    dist = {
        0:    80,    # IBP
        10:   145,
        30:   295,
        50:   450,
        70:   650,
        90:   945,
        95:  1030,
        100: 1100,   # EP
    }
)

heavy_sour = Crude(
    name = "Heavy Sour",
    api = 22.0,
    sulfur_wt = 0.032,
    dist = {
        0:    95,    # IBP
        10:   250,
        30:   475,
        50:   715,
        70:   950,
        90:  1180,
        95:  1275,
        100: 1350,   # EP
    }
)


def get_yields(crude: Crude, cuts: dict[str, float]) -> dict[str, float]:
    yields = {}
    low = 0.0

    for cut_name, cut_ep in cuts.items():
        yields[cut_name] = crude.cut_yield(cut_ep, low)
        low = cut_ep
    
    yields["vacuum_residue"] = crude.cut_yield(crude.dist[100], low)

    return yields

def get_margin(crude: Crude, prices: dict[str, float]) -> dict[str, float]:
    yields = get_yields(crude, CUTS)
    revenue = 0.0

    for stream_name, volume_pct in yields.items():
        revenue += (volume_pct / 100 * prices[f"stream_{stream_name}"])

    return revenue - (prices[f"crude_{crude.name.lower()}".replace(" ", "_")])

fcc_test = fcc(
    name = "FCC",
    capacity = 100000,
    feed_rate = 100000,
    yields = {
        "light_cat_naphtha":  (37.0,  0.28, -0.036),
        "heavy_cat_naphtha":  (10.0,  0.07, -0.009),
        "lpg":                (18.0,  0.55,  0.0),
        "light_cycle_oil":    (18.0, -0.60,  0.0),
        "main_column_bottoms":( 8.0, -0.35,  0.0),
        },
    severity = 77,
    base_severity = 73
)

print(fcc_test.get_yield())