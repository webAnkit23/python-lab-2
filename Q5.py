p = int(input("Loan Amount:\n"))
annual_rate = float(input("annual interest rate in %:\n"))
years = int(input("Loan Tenure in years:\n"))

R = annual_rate/(12*100)
N = years*12
EMI = (p * R * (1 + R)**N / (1 + R)**N - 1)
print("monthly EMI :",EMI)


