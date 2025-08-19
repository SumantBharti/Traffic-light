# Ask the user to input the color of a traffic light
# Traffic Light Decision
color = input("Enter the traffic light color (red, yellow, green): ").lower()

# Decision based on the input
if color == "red":
    print("Stop")
elif color == "yellow":
    print("Slow down")
elif color == "green":
    print("Go")
else: 
    print("Invalid color")
