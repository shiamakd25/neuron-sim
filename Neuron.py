import numpy as np
from constants import *

def apply_pulse(t, pulse_strength):
    if (10 <= t <= 11) or (30 <= t <= 31):
        return pulse_strength
    
    return 0.0

class Neuron:
    def __init__(self, V0):
        self.voltage = V0
        self.m = 0
        self.h = 0
        self.n = 0
        
    def calculate_rates(self):
        # Sodium activation
        alpha_m = (1.0 if np.isclose(self.voltage, -40)
                   else 0.1 * (self.voltage + 40) / 
                   (-np.expm1(-(self.voltage + 40) / 10))
        )
    
        beta_m = 4 * np.exp(-(self.voltage + 65) / 18)
    
        # Sodium inactivation
        alpha_h = 0.07 * np.exp(-(self.voltage + 65) / 20)
    
        beta_h = 1 / (1 + np.exp(-(self.voltage + 35) / 10))
    
        # Potassium activation
        alpha_n = (0.1 if np.isclose(self.voltage, -55)
                   else 0.01 * (self.voltage + 55) / 
                   (-np.expm1(-(self.voltage + 55) / 10))
        )
    
        beta_n = 0.125 * np.exp(-(self.voltage + 65) / 80)
    
        return alpha_m, beta_m, alpha_h, beta_h, alpha_n, beta_n
    
    def hodgkin_huxley(self, t, y):
        self.voltage, self.m, self.h, self.n = y
        alpha_m, beta_m, alpha_h, beta_h, alpha_n, beta_n = self.calculate_rates()
    
        # Ionic currents
        INa = gNa * (self.m**3) * self.h * (self.voltage - ENa)
        IK = gK * (self.n**4) * (self.voltage-EK)
        IL = gL * (self.voltage - EL)
    
        # Calculate voltage change
        I = apply_pulse(t, 10)
    
        dVdt = (I - INa - IK - IL) / Cm
    
        dmdt = alpha_m * (1 - self.m) - beta_m * self.m
        dhdt = alpha_h * (1 - self.h) - beta_h * self.h
        dndt = alpha_n * (1 - self.n) - beta_n * self.n
    
        return [dVdt, dmdt, dhdt, dndt]