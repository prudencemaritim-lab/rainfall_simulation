import random

days=7     
rain_probability=0.3  #30%chance of rain

print("Rainfall Simulation for a Week:")

for day in range(1,days+1):
    #Generate a random number between 0 and 1
    if random.random()<rain_probability:
        print(f"Day{day}:Rain")
    else:
        print(f"Day{day}:No Rain")

print (                                                                   

)
import random

days=30    
rain_probability=0.5  #50%chance of rain

print("Rainfall Simulation for a month:")

for day in range(1,days+1):
    #Generate a random number between 0 and 1
    if random.random()<rain_probability:
        print(f"Day{day}:Rain")
    else:
        print(f"Day{day}:No Rain")