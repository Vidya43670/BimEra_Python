# random numbers b/w 50 to 200
import random

area = random.randint(50, 200)
print("Area is", area)

if area > 100 and area <= 200:
    print("No of people needed is 32")

elif area > 50 and area <= 100:
    print("No of people needed is 16")

elif area == 50:
    print("No of people needed is 8")

else:
    print("No of people needed is 4")