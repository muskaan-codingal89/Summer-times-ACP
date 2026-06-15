# Python program to find the multiplication table of a number

# Step 1: Take input from the user and convert it to an integer
num = int(input("Enter a number: "))

# Step 2: Use a conditional statement to validate the input
if num <= 0:
    print("Please enter a positive number greater than 0.")
else:
    print(f"--- Multiplication Table for {num} ---")
    
    # Initialize a counter
    count = 1
    
    # Step 3: Use a conditional loop to print the table up to 10
    while count <= 10:
        result = num * count
        print(f"{num} x {count} = {result}")
        
        # Increment the counter to avoid an infinite loop
        count += 1