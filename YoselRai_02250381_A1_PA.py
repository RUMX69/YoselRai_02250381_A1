def check_perfect_number(num):
    """
    Check if a number is a perfect number.

    A perfect number is a positive integer that is equal to the sum of its proper divisors.

    Args:
        num (int): The number to check.

    Returns:
        bool: True if num is a perfect number, False otherwise.
    """
    if num < 1:
        print("number should be a positive integer.")
    divid_sum = 0
    for i in range(1, num):
        if num % i == 0:
            divid_sum += i
    return divid_sum == num


def perfect_number_sum_cal():
    """
    Find and sum all perfect numbers within a user-specified range.

    Prompts the user for a range and prints all perfect numbers in that range,
    as well as their total sum.
    """
    try:
        print("Finding Perfect numbers in Range")
        start = int(input("Enter starting number of range: "))
        end = int(input("Enter ending number of range: "))
        
        while start > end:
            print("Error: Starting number should be less than or equal to ending number.")
            start = int(input("Enter starting number of range: "))
            end = int(input("Enter ending number of range: "))
            back=input("Do you want to continue? (Y/N): ").upper()
            if back == "N":
                return
            
        perfect_sum = 0
        perfect_numbers=[]

        for num in range(start, end + 1):
            if check_perfect_number(num):
                perfect_numbers.append(num)
                perfect_sum += num

        print(f"Perfect numbers in range {start} to {end}: {perfect_numbers}")
        print(f"Total sum of perfect numbers: {perfect_sum}")

    except ValueError:
        print("Error: Please enter valid integers.")


def weight_unit_converter():
    """
    Convert weight between kilograms and pounds.

    Prompts the user for a weight and the conversion direction, then prints the converted value.
    """
    try:
        weight = float(input("Enter weight vlue:  "))
        direction = input("Enter conversion direction ( K for kilograms(kg) to pounds, P for pounds(lbs) to kilograms): ").upper()
        
        while direction not in ["K", "P"]:
            print("Error: Please enter 'K' or 'P' for conversion direction.")
            direction = input("Enter conversion direction ( K for kilograms(kg) to pounds, P for pounds(lbs) to kilograms): ").upper()
            back=input("Do you want to continue? (Y/N): ").upper()
            if back == "N":
                return

        if direction == "K":
            convert = weight * 2.20462
            print(f"{weight} kg = {convert} lbs")
        elif direction == "P":
            convert = weight / 2.20462
            print(f"{weight}lbs = {convert} kg")
        else:
            print("Error: Please enter 'K' or 'P' for conversion direction.")
    
    except ValueError:
        print("Error: Please enter a valid number for weight.")


def vowel_counter():
    """
    Count the number of vowels in a user-input text.

    Prompts the user for text and prints the number of vowels found.
    """
    text = input("Enter any text: ")
    vowels = "aeiouAEIOU"
    vcount = 0

    for letter in text:
        if letter in vowels:
            vcount += 1

    if vcount == 0:
        print("No vowels found in the given text.")

    print(f"Number of vowels in the given text is: {vcount}")


def avg_range_finder():
    """
    Calculate the average and range of a list of numbers entered by the user.

    Prompts the user for the number of values, then for each value, and prints the average and range.
    """
    try:
        ncount = int(input("Enter how many numbers you want to put: "))
        nums = []

        if ncount <= 0:
            print("Error: Please enter a positive number.")
            return
        
        for i in range(ncount):
            num = float(input(f"Enter nmber {i+1}: "))
            nums.append(num)
        
        avg = sum(nums) / len(nums)
        rag = max(nums) - min(nums)

        print(f"Numbers that you hvae entered: {nums}")
        print(f"Average of the given numbers is: {avg}")
        print(f"Range of the given numbers is: {rag} " )

    except ValueError:
        print("Error: Please enter valid numbers.")


def string_reverser_word_count():
    """
    Reverse a user-input string and count the number of words.

    Prompts the user for text, prints the reversed text and the word count.
    """
    text = input("Enter any text: ")

    rev_text = text[::-1]

    words = text.split()
    count_words = len(words)

    print(f"Your reversed text is: {rev_text}")
    print(f"Total  number of words is: {count_words}")


'''def specific_word_counter():
    """
    Count occurrences of specific words in a remote text file.

    Downloads a text file from a URL and counts the occurrences of 'is', 'are', 'has', and 'have'.
    """
    import urllib.request
    import ssl

    try:

        ssl._create_default_https_context = ssl._create_unverified_context

        url = "https://gist.github.com/konrados/a1289ade329ac6f4598ebf5ee3dbcb3c"

        with urllib.request.urlopen(url) as response:
            content = response.read().decode('utf-8')

        content_lower = content.lower()

        specific_words = ["is", "are", "has", "have"]
        count_words = {}

        for word in specific_words:
            count_words[word] = content_lower.count(word.lower())

        print("Count of specific words: ")
        
        for word, count in count_words.items():
            print(f"{word}: {count}")
        
    except Exception as e:
        print(f"Error: please check your internet connection and try again.")'''

def specific_word_counter():
    """
    Count occurrences of specific words in a local text file.

    Reads the file 'text.txt' from the current directory and counts how many times
    the words 'is', 'are', 'has', and 'have' appear (case-insensitive).
    Prints the count for each word. If the file cannot be read, prints an error message.
    """
    
    try:
        swords = ["is", "are", "has", "have"]
        iss = 0
        are = 0
        has = 0
        have = 0

        with open("text.txt", "r") as file:
            text = file.read().lower()
            words = text.split()

            for swords in words:
                if swords == "is":
                    iss += 1
                elif swords == "are":
                    are += 1
                elif swords == "has":
                    has += 1
                elif swords == "have":
                    have += 1
                
        print(f"Count of specific words: \nis: {iss}\nare: {are}\nhas: {has}\nhave: {have}")
    except Exception as e:
        print("Error: please try again.")
    


def display_menu():
    """
    Display the main menu of available functions.
    """
    print("\n" + "="*150)
    print()
    print("1. Perfect Number Sum Calculator")
    print("2. Weight Unit Converter")
    print("3. Vowel Counter")
    print("4. Average and Range Finder")
    print("5. String Reverser with Word Count")
    print("6. Specific Word Counter")
    print("7. Exit")
    print()
    print("="*150)
    print()


def main():
    """
    Main function to run the menu-driven program.

    Continuously displays the menu and executes the selected function until the user chooses to exit.
    """
    print("ヾ(≧ ▽ ≦ *)o Hello! Welcome to the Python Function Menu Program!! (❁ ´◡` ❁)")

    while True:
        display_menu()

        try:
            choice = int(input("(👉ﾟヮﾟ)👉 Please select a function (1-7): "))

            if choice == 1:
                perfect_number_sum_cal()
            elif choice == 2:
                weight_unit_converter()
            elif choice == 3:
                vowel_counter()
            elif choice == 4:
                avg_range_finder()
            elif choice == 5:
                string_reverser_word_count()
            elif choice == 6:
                specific_word_counter()
            elif choice == 7:
                print("Exiting the program. Goodbye! ( ┬┬﹏┬┬ )")
                break

            if choice != 7:
                while True:
                    cont_choice = input("( ´･ω･` )? Would you like to try another function? (Y/N): ").strip().upper()
                    if cont_choice == "N":
                        print("Exiting the program. Goodbye! ( ┬┬﹏┬┬ )")
                        exit()
                    elif cont_choice == "Y":
                        break
                    else:
                        print("Error: Please enter 'Y' or 'N'.")
        except ValueError:
            print("Error: Please enter a valid choice (1-7).")

if __name__ == "__main__":
    main()