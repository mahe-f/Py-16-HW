# Function to find square values and filter odd/even squares
def square_filter(start, end):
    squares = []         # to store square values
    odd_squares = []     # to store odd square values
    even_squares = []    # to store even square values

    # Generate squares
    for num in range(start, end + 1):
        sq = num * num
        squares.append(sq)

        # Check odd/even
        if sq % 2 == 0:
            even_squares.append(sq)
        else:
            odd_squares.append(sq)

    # Printing results
    print("All square values:", squares)
    print("Odd square values:", odd_squares)
    print("Even square values:", even_squares)


# Taking input from user
start_range = int(input("Enter beginning of range: "))
end_range = int(input("Enter end of range: "))

# Calling the function
square_filter(start_range, end_range)
