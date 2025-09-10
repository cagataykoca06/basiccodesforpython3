import random
weight = random.randint(1, 15)

print("Your package is " + str(weight) + " lb")

ground_shipping = ""
price_per_pound = 0
flat_charge_of_ground_shipping = 20
prem = 0

if weight <= 2:
  price_per_pound += 1.50
  prem += 4.5
elif weight <= 6:
  price_per_pound += 3
  prem += 9
elif weight <= 10:
  price_per_pound += 4 
  prem += 12
else:
  price_per_pound += 4.75
  prem += 14.25

cost_gr = float(price_per_pound * weight + 20)
print("Ground Shipping: " + str(cost_gr) + " $")
cost_gr_prem = float(prem * weight)
print("Ground Shipping Premium: " + str(cost_gr_prem) + " $")



