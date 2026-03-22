# Import system-specific parameters (needed for command-line arguments)
import sys

# Import custom functions from our local 'stats.py' file
from stats import amount
from stats import chara
from stats import sorted_chars

# Define a function to read the book file
def get_book_text(filepath):
    # Open the file safely (auto-closes when done) and assign it to 'f'
    with open(filepath) as f:
        # Read all contents of the file and return it as a string
        return f.read()

# Define the main function that runs the program logic
def main():
    # sys.argv is a list of arguments passed in the terminal
    # argv[0] is the script name, argv[1] is the first argument (the book path)
    # Check if we have exactly 2 items (script name + 1 argument)
    if len(sys.argv) != 2:
        # If not, tell the user how to run it correctly
        print("Usage: python3 main.py <path_to_book>")
        # Exit the program with code 1 (means an error occurred)
        sys.exit(1)
    
    # Assign the second argument (index 1) to the variable filepath
    filepath = sys.argv[1]

    # Call our function to get the text from the file
    text = get_book_text(filepath)
    
    # Call stats functions to analyze the text
    numbers = amount(text)       # Get total word count
    word = chara(text)           # Get character count dictionary
    sorty = sorted_chars(word)   # Sort the characters (usually by count)

    # Print the report header
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    
    # Print the word count section
    print("----------- Word Count ----------")
    print(f"Found {numbers} total words")
    
    # Print the character count section
    print("--------- Character Count -------")
    # Loop through each item in the sorted list
    for sort in sorty:
        # Only print if the character is a letter (ignore numbers/symbols)
        if sort["char"].isalpha():
            # Print the character and its count using f-string
            print(f"{sort['char']}: {sort['num']}")
            
    # Print the report footer
    print("============= END ===============")

# Run the main function to start the program
# (Pro Tip: Later you'll see 'if __name__ == "__main__":' but this works for now!)
main()