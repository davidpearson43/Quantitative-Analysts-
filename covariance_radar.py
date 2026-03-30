import pandas as pd
import numpy as np

def get_returns(df):
    # log returns are better than normal percentage returns for this
    # shift(1) gets yesterday's price to compare with today's
    log_returns = np.log(df / df.shift(1)).dropna()
    return log_returns

def make_matrices(returns_data):
    # multiply by 365 because energy markets are open every day!
    cov_matrix = returns_data.cov() * 365
    corr_matrix = returns_data.corr()
    
    return cov_matrix, corr_matrix

# creating some fake data to test if the math works
np.random.seed(42)
dates = pd.date_range(start='2025-01-01', periods=100)

fake_data = pd.DataFrame({
    'Price': np.random.normal(100, 5, 100),
    'Weather': np.random.normal(15, 3, 100),
    'Defaults': np.random.normal(2, 0.5, 100)
}, index=dates)

# print(fake_data.head()) # used this to check if data was generating right

my_returns = get_returns(fake_data)
cov, corr = make_matrices(my_returns)

print("Covariance Matrix:")
print(cov)
print("----------")
print("Correlation Matrix:")
print(corr)
