def generate_flag(width, height):
    # Ensure the dimensions are valid numbers
    if not isinstance(width, int) or not isinstance(height, int):
        print("Width and height must be integers.")
        return None

    if width < 4 or height < 3:
        print("Flag dimensions are too small. Minimum width is 4 and minimum height is 3.")
        return None

    if width < height:
        width, height = height, width

    if height % 3 != 0:
        height -= height % 3


    second_row = height // 3
    third_row = 2 * height // 3

    flag = []

    for i in range(height):
        if i < second_row:
            flag.append(["⬛"] * width)
        elif i < third_row:
            flag.append(["⬜"] * width) 
        else:
            flag.append(["🟩"] * width)
    
    # Add the red triangle to the flag
    for i in range(height // 2):
        for j in range(width):
            if j <= i:
                flag[i][j] = "🟥"
    for i in range(height // 2, height):
        for j in range(width):
            if j < height - i:
                flag[i][j] = "🟥"

    
            
    # Convert each row from a list of characters to a string
    flag = ["".join(row) for row in flag]

    return flag
    

def write_flag_to_file(flag, filename="palestinian_flag.txt"):
    if not flag:  # Check if the flag is None or empty
        print("No flag generated. Please check the input dimensions.")
        return

    with open(filename, "w", encoding="utf-8") as file:
        for line in flag:
            file.write(line + "\n")
    print(f"Flag written to {filename}")

def main():
    try:
        # Get dimensions from user
        width = int(input("Enter the width of the flag: "))
        height = int(input("Enter the height of the flag: "))
    except ValueError:
        print("Please enter valid integer dimensions.")
        return

    # Generate the flag pattern
    flag = generate_flag(width, height)

    # Show the flag in the terminal and write it to a text file
    if flag:
        print("\n".join(flag))
    write_flag_to_file(flag)

if __name__ == "__main__":
    main()
