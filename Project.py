print("===== INCOME TAX CALCULATOR =====")
print()
 
# Step 1: Take input
income = float(input("Enter your yearly income (in Rs): "))
 
# Step 2: Deductions (Old Regime)
print()
print("-- Enter Deductions (type 0 if not applicable) --")
d_80c      = float(input("Section 80C (PF, LIC, etc.)  max 1,50,000 : Rs "))
d_80d      = float(input("Health Insurance 80D         max 25,000   : Rs "))
d_hra      = float(input("HRA Exemption                             : Rs "))
d_homeloan = float(input("Home Loan Interest           max 2,00,000 : Rs "))
 
# Cap deductions at limits
if d_80c > 150000:
    d_80c = 150000
if d_80d > 25000:
    d_80d = 25000
if d_homeloan > 200000:
    d_homeloan = 200000
 
standard_deduction = 50000   # fixed for old regime
 
total_deductions = d_80c + d_80d + d_hra + d_homeloan + standard_deduction
 
# Step 3: Taxable income
taxable_old = income - total_deductions
if taxable_old < 0:
    taxable_old = 0
 
# Step 4: Tax calculation - OLD REGIME
if taxable_old <= 250000:
    tax_old = 0
elif taxable_old <= 500000:
    tax_old = (taxable_old - 250000) * 0.05
elif taxable_old <= 1000000:
    tax_old = 12500 + (taxable_old - 500000) * 0.20
else:
    tax_old = 112500 + (taxable_old - 1000000) * 0.30
 
# Rebate 87A - if taxable income <= 5 lakh, no tax
if taxable_old <= 500000:
    tax_old = 0
 
# Add 4% cess
cess_old = tax_old * 0.04
total_tax_old = tax_old + cess_old
 
# Step 5: Tax calculation - NEW REGIME
# Standard deduction of 75,000 in new regime
taxable_new = income - 75000
if taxable_new < 0:
    taxable_new = 0
 
if taxable_new <= 300000:
    tax_new = 0
elif taxable_new <= 600000:
    tax_new = (taxable_new - 300000) * 0.05
elif taxable_new <= 900000:
    tax_new = 15000 + (taxable_new - 600000) * 0.10
elif taxable_new <= 1200000:
    tax_new = 45000 + (taxable_new - 900000) * 0.15
elif taxable_new <= 1500000:
    tax_new = 90000 + (taxable_new - 1200000) * 0.20
else:
    tax_new = 150000 + (taxable_new - 1500000) * 0.30
 
# Rebate 87A - if taxable income <= 7 lakh, no tax
if taxable_new <= 700000:
    tax_new = 0
 
# Add 4% cess
cess_new = tax_new * 0.04
total_tax_new = tax_new + cess_new
 
# Step 6: Show Results
print()
print("========== RESULTS ===========")
print()
print("--- OLD REGIME ---")
print("Total Deductions  : Rs", round(total_deductions))
print("Taxable Income    : Rs", round(taxable_old))
print("Tax               : Rs", round(tax_old))
print("Cess (4%)         : Rs", round(cess_old))
print("Total Tax         : Rs", round(total_tax_old))
print("Money in Hand     : Rs", round(income - total_tax_old))
 
print()
print("--- NEW REGIME ---")
print("Standard Deduction: Rs 75,000 (auto)")
print("Taxable Income    : Rs", round(taxable_new))
print("Tax               : Rs", round(tax_new))
print("Cess (4%)         : Rs", round(cess_new))
print("Total Tax         : Rs", round(total_tax_new))
print("Money in Hand     : Rs", round(income - total_tax_new))
 
print()
print("--- WHICH IS BETTER? ---")
if total_tax_old < total_tax_new:
    saved = total_tax_new - total_tax_old
    print("OLD REGIME is better! You save Rs", round(saved))
elif total_tax_new < total_tax_old:
    saved = total_tax_old - total_tax_new
    print("NEW REGIME is better! You save Rs", round(saved))
else:
    print("Both regimes give the same tax!")
 
print()
print("=================================")
