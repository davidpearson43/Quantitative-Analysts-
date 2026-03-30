import numpy as np
import pandas as pd
import yfinance as yf

def get_stock_data_and_vol(tickers, start_date, end_date):
    results = {}
    
    for ticker in tickers:
        try:
            # download data from yahoo finance API
            data = yf.download(ticker, start=start_date, end=end_date, progress=False)
            
            if len(data) == 0:
                print("No data found for " + ticker)
                continue
            
            # get just the close prices
            close = data['Close']
            
            # calculate daily then yearly volatility
            returns = np.log(close / close.shift(1)).dropna()
            daily_vol = np.std(returns)
            yearly_vol = daily_vol * np.sqrt(365) # square root of time rule
            
            results[ticker] = yearly_vol
            print("Success! Volatility for " + ticker + " is " + str(yearly_vol))

        except Exception as e:
            # print error if the API breaks or ticker is wrong
            print("Uh oh, something went wrong with " + ticker)
            print(e)
            results[ticker] = "Error"
            
    return results

# test it out
my_list = ['CL=F', 'NG=F', 'FAKE_TICKER_TO_TEST_ERROR']

print("Getting data...")
final_report = get_stock_data_and_vol(my_list, '2025-01-01', '2025-12-31')
# print(final_report)
