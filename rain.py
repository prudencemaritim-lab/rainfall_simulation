import random

days=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
rain_probability=0.3

for day in days:
    if random.random()<rain_probability:
        print(f"{day}:Rain")
    else:
        print(f"{day}:No Rain")