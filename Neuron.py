import numpy as np
from constants import *

class Neuron:
    def __init__(self):
        V0 = -65.0

        rates = calculate_rates(V0)
        
        alpha_m, beta_m, alpha_h, beta_h, alpha_n, beta_n = rates
        
        m0 = alpha_m / (alpha_m + beta_m)
        h0 = alpha_h / (alpha_h + beta_h)
        n0 = alpha_n / (alpha_n + beta_n)
        
        self.init_conditions = [V0, m0, h0, n0]
        
    def calculate_rates(V):
        # Sodium activation
        alpha_m = (1.0 if np.isclose(V, -40)
                   else 0.1 * (V + 40) / 
                   (-np.expm1(-(V + 40) / 10))
        )
    
        beta_m = 4 * np.exp(-(V + 65) / 18)
    
        # Sodium inactivation
        alpha_h = 0.07 * np.exp(-(V + 65) / 20)
    
        beta_h = 1 / (1 + np.exp(-(V + 35) / 10))
    
        # Potassium activation
        alpha_n = (0.1 if np.isclose(V, -55)
                   else 0.01 * (V + 55) / 
                   (-np.expm1(-(V + 55) / 10))
        )
    
        beta_n = 0.125 * np.exp(-(V + 65) / 80)
    
        return alpha_m, beta_m, alpha_h, beta_h, alpha_n, beta_n
    
    def hodgkin_huxley(t, y, activation):
        V, m, h, n = y
        alpha_m, beta_m, alpha_h, beta_h, alpha_n, beta_n = calculate_rates(V)
    
        # Ionic currents
        INa = gNa * (m**3) * h * (V - ENa)
        IK = gK * (n**4) * (V-EK)
        IL = gL * (V - EL)
    
        # Calculate voltage change
        I = activation
    
        dVdt = (I - INa - IK - IL) / Cm
    
        dmdt = alpha_m * (1 - m) - beta_m * m
        dhdt = alpha_h * (1 - h) - beta_h * h
        dndt = alpha_n * (1 - n) - beta_n * n
    
        return [dVdt, dmdt, dhdt, dndt]