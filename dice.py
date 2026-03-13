import random

rolls=10
target_number=6
count_sixes=0

print(f"rolling a die {rolls}times...")

for roll in range(1,rolls+1):
    result=random.randint(1,6)

    if result==target_number:
        count_sixes+=1
        print(f"Roll {roll}:{result}<- here is a six!")
    else:
        print(f"Roll {roll}:{result}")
print("_"*20)
print(f"Total 6s rolled:{count_sixes}")
print(f"Percentage:{(count_sixes/rolls)*100}%")