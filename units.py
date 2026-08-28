class unit:
    def __init__(self, name: str, capacity: float, feed_rate: float):
        self.name = name
        self.capacity = capacity
        self.feed_rate = feed_rate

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
    
class fcc(unit):
    def __init__(self, name: str, capacity: float, feed_rate: float, yields: dict[str, tuple[float, float, float]], severity: float, base_severity: float = 73):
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
        


