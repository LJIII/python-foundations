name = input("Whats your Name?:")
steps_walked = input("How Many Steps Did You Walk Today?:")
steps = int(steps_walked)
if steps >= 10000:
    print(f"Good Job! You crushed your goal: {name}")
else:
    print(f"Keep moving: {name}")
 