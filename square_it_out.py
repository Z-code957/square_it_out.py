def process_squares_in_range():
    try:
        start = int(input("Enter the starting number of the range: "))
        end = int(input("Enter the ending number of the range: "))
    except ValueError:
        print("Invalid input. Please enter integers for the range.")
        return

    squared_numbers = []
    for num in range(start, end + 1):  # Include the 'end' number in the range
        squared_numbers.append(num ** 2)

    odd_squares = []
    even_squares = []

    for square in squared_numbers:
        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)

    print("\nSquared Numbers:", squared_numbers)
    print("Odd Square Values:", odd_squares)
    print("Even Square Values:", even_squares)

# Call the function to execute the process
process_squares_in_range()