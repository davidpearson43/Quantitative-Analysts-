import numpy as np
import pandas as pd
import matplotlib.pyplot as plt # imported this but haven't used it for graphing yet

# function to run the simulation
def do_monte_carlo(start_cash, expected_return, vol, days_total, num_sims=10000):
    # time step
    dt = (days_total/365) / days_total
    
    # make an empty array to hold the data
    paths = np.zeros((days_total + 1, num_sims))
    paths[0] = start_cash
    
    # generate random numbers for the shocks
    # np.random.seed(42) # uncomment to test with the same numbers
    Z = np.random.standard_normal((days_total, num_sims))
    
    # loop through the days
    for t in range(1, days_total + 1):
        # big math formula for geometric brownian motion I found online
        paths[t] = paths[t-1] * np.exp((expected_return - 0.5 * vol**2) * dt + vol * np.sqrt(dt) * Z[t-1])
        
    return paths

def get_var(paths):
    # gets the worst case scenario (bottom 5%)
    end_values = paths[-1]
    worst_case = np.percentile(end_values, 5) 
    
    var_amount = paths[0][0] - worst_case
    return worst_case, var_amount

# --- running the test ---
start = 2000000
drift = 0.05
volatility = 0.20

my_paths = do_monte_carlo(start, drift, volatility, 90)
floor, var = get_var(my_paths)

print("Expected value is:", start * (1 + drift * (90/365)))
print("95% limit:", floor)
print("VaR is:", var)
