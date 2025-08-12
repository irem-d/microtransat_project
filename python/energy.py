import math, random

def simulate_solar(hour:int):
    peak = 13
    irradiance = max(0, math.exp(-0.5*((hour-peak)/4)**2))
    irradiance = irradiance * (0.7 + 0.6*random.random())
    return round(irradiance,3)

class EnergyState:
    def __init__(self, battery_capacity_wh=1500.0, soc=0.8):
        self.capacity = battery_capacity_wh
        self.soc = soc
        self.mode = "normal"

    def UpdateEnergyState(self, hour:int, consumption_wh=20.0):
        solar = simulate_solar(hour) * 200.0
        net = solar - consumption_wh
        delta_frac = net / self.capacity
        self.soc += delta_frac
        self.soc = max(0.0, min(1.0, self.soc))
        if self.soc < 0.20:
            self.mode = "power_saving"
        else:
            self.mode = "normal"
        return {"hour":hour, "solar_wh":round(solar,2), "soc": round(self.soc,3), "mode": self.mode}
