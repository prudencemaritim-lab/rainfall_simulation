import matplotlib.pyplot as plt

def simulate_population(starting_pop,growth_rate,years ):
    populations=[starting_pop] 
   
    for year in range(1, years + 1):
        # Formula: Next population = current population * (1 + growth rate)
        next_pop = populations[-1] * (1 + growth_rate)
        populations.append(next_pop)
        
    return populations

initial_population = 120
rate = 0.05              
duration = 20    
results = simulate_population(initial_population, rate, duration)

# Plotting the results
plt.figure(figsize=(10, 6))
plt.plot(range(duration + 1), results, marker='o', linestyle='-', color='b')
plt.title(f"Plant Population Growth (Rate: {rate*100}%)")
plt.xlabel("Time (Cycles)")
plt.ylabel("Population Size")
plt.grid(True)
plt.show()

# Displaying text results
for i, pop in enumerate(results):
    print(f"Cycle {i}: {pop:.2f}")

    #simulation 2
def simulate_population(starting_pop,growth_rate,years ):
    populations=[starting_pop] 
   
    for year in range(1, years + 1):
        # Formula: Next population = current population * (1 + growth rate)
        next_pop = populations[-1] * (1 + growth_rate)
        populations.append(next_pop)
        
    return populations

initial_population = 120
rate = 0.2            
duration = 20    
results = simulate_population(initial_population, rate, duration)

# Plotting the results
plt.figure(figsize=(10, 6))
plt.plot(range(duration + 1), results, marker='o', linestyle='-', color='b')
plt.title(f"Plant Population Growth (Rate: {rate*100}%)")
plt.xlabel("Time (Cycles)")
plt.ylabel("Population Size")
plt.grid(True)
plt.show()
