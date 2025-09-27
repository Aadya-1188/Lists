# Function to calculate square values and separate odd/even
def square_values(start, end):
    squares = [i**2 for i in range(start, end+1)]  # list of squares
    
    even_squares = [num for num in squares if num % 2 == 0]
    odd_squares = [num for num in squares if num % 2 != 0]
    
    print("All squares:", squares)
    print("Even squares:", even_squares)
    print("Odd squares:", odd_squares)

# Example usage
square_values(1, 10)
