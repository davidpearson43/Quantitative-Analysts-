# Quantitative Risk & Finance Models

Hi, I'm David. I have a background in Physics and I'm currently studying for my MSc in Maths, Finance & Software Development. 

This repository contains a few Python projects I've built to help automate financial forecasting and improve risk modelling. My main focus right now is using programmatic data pipelines and stochastic simulations to replace fragile, static Excel models.

## The Scripts

### 1. Monte Carlo Risk Simulator (`monte_carlo_var.py`)
I built this script to run Monte Carlo simulations using Geometric Brownian Motion. Instead of relying on a single deterministic budget, this simulates 10,000 future price/cashflow pathways based on historical volatility. 
* **Key feature:** It calculates a 95% Value at Risk (VaR) floor, which is a much safer way to view liquidity risk and cashflow thresholds.

### 2. Statistical Correlation Radar (`covariance_radar.py`)
In real markets, risks don't happen in isolation. I wrote this script to calculate the continuous logarithmic returns of multiple assets or variables (like energy prices vs. weather volume). 
* **Key feature:** It generates annualized covariance and correlation matrices to mathematically identify how different risks are entangled.

### 3. Automated Telemetry Engine (`telemetry_engine.py`)
A data pipeline script that connects to external APIs (like Yahoo Finance) to pull down non-stationary time-series data.
* **Key feature:** I built in production-grade exception handling (`try...except`). If the API goes down or a ticker is broken, the script catches the error and keeps running instead of crashing the whole pipeline. It then calculates the annualized volatility for the assets.
