class unit:
    def __init__(self, name: str, capacity: float, feed_rate: float):
        self.name = name
        self.capacity = capacity
        self.feed_rate = feed_rate

class converter(unit):
    def __init__(self, name: str, capacity: float, feed_rate: float, yields: dict[str, tuple[float, float, float]], severity: float, base_severity: float):
        super().__init__(name, capacity, feed_rate)
        self.yields = yields
        self.severity = severity
        self.base_severity = base_severity

    def get_yield(self) -> dict[str, float]:
        delta = self.severity - self.base_severity
        products = {}

        for product, (base, linear, quadratic) in self.yields.items():
            pct = base + linear * delta + quadratic * delta **2
            products[product] = max(0, pct) * self.feed_rate / 100
        
        return products
# class gas_plant(unit):
#     pass

# class merox_treater(unit):
#     pass

# class sulfur_plant(unit):
#     pass

# class isom(unit):
#     pass

# class hydrotreater(unit):
#     pass

# class reformer(unit):
#     pass

# class cdu(unit):
#     pass

# class vdu(unit):
#     pass

# class dcu(unit):
#     pass

# class alky(unit):
#     pass

# class hydrocracker(unit):
#     pass

FCC_YIELDS = {
        "light_cat_naphtha":  (37.0,  0.28, -0.036),
        "heavy_cat_naphtha":  (10.0,  0.07, -0.009),
        "lpg":                (18.0,  0.55,  0.0),
        "light_cycle_oil":    (18.0, -0.60,  0.0),
        "main_column_bottoms":( 8.0, -0.35,  0.0),
        }

#defaulted fcc feed rate to 0
#will need to figure out severity
class fcc(converter):
    
    def __init__(self, capacity: float, feed_rate: float, name: str = "fcc"):
        super().__init__(name,
        capacity,
        feed_rate=0,
        yields=FCC_YIELDS,
        severity=float,
        base_severity=73)

    
        


