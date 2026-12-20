import ast


class PythonQuestions:
    """52 beginner-friendly Python interview programs in one class."""

    total_questions = 52

    # 1. Reverse a string using a for loop
    def reverse_str(self, input_str: str) -> str:
        """Reverse a string using a for loop. Raises TypeError when input is not a string."""
        if not isinstance(input_str, str):
            raise TypeError("Input must be a string")
        result = ""
        for char in input_str:
            result = char + result
        return result

    # 2. Find the largest element in a list
    def largest(self, numbers: list) -> int | float:
        """Return the largest numeric value from a non-empty list."""
        if not isinstance(numbers, list):
            raise TypeError("Input must be a list")
        if not numbers:
            raise ValueError("List cannot be empty")
        for item in numbers:
            if not isinstance(item, (int, float)) or isinstance(item, bool):
                raise TypeError("All list items must be numbers")
        largest_num = numbers[0]
        for item in numbers[1:]:
            if item > largest_num:
                largest_num = item
        return largest_num

    # 3. Check whether a number is prime
    def is_prime(self, number: int) -> bool:
        """Check whether an integer is prime using trial division."""
        if not isinstance(number, int) or isinstance(number, bool):
            raise TypeError("Input must be an integer")
        if number < 2:
            return False
        divisor = 2
        while divisor * divisor <= number:
            if number % divisor == 0:
                return False
            divisor += 1
        return True

    # 4. Find primes between 100 and 200
    def primes_100_200(self) -> list[int]:
        """Return all prime numbers from 100 through 200."""
        return [number for number in range(100, 201) if self.is_prime(number)]

    # 5. Factorial using a loop
    def factorial(self, number: int) -> int:
        """Calculate factorial iteratively; reject negative integers."""
        if not isinstance(number, int) or isinstance(number, bool):
            raise TypeError("Input must be an integer")
        if number < 0:
            raise ValueError("Factorial is not defined for negative integers")
        result = 1
        for value in range(2, number + 1):
            result *= value
        return result

    # 6. Check whether a string is a palindrome
    def is_palindrome(self, text: str) -> bool:
        """Check palindrome status after ignoring case and non-alphanumeric characters."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        cleaned = "".join(char.lower() for char in text if char.isalnum())
        return cleaned == self.reverse_str(cleaned)

    # 7. Count vowels in a string
    def count_vowels(self, text: str) -> int:
        """Count English vowels in a string, ignoring letter case."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        return sum(1 for char in text.lower() if char in "aeiou")

    # 8. Find the second-largest distinct number
    def second_largest(self, numbers: list):
        """Find the second-largest distinct value using a loop."""

        if not numbers:
            raise ValueError("List cannot be empty.")

        largest = numbers[0]
        second = None

        for number in numbers[1:]:
            if number > largest:
               second = largest
               largest = number

            elif number != largest and (second is None or number > second):
               second = number

        if second is None:
           raise ValueError("Second-largest distinct number does not exist.")

        return second

    # 9. Calculate the sum of digits of a given integer.
    def sum_digits(self, number: int) -> int:
        """Return the sum of the digits of an integer."""
        if not isinstance(number, int) or isinstance(number, bool):
            raise TypeError("Input must be an integer")
        return sum(int(char) for char in str(abs(number)))

    # 10. Remove duplicates while preserving order, without set
    def remove_duplicates(self, numbers: list) -> list:
        """Remove duplicate list items while preserving their original order, without set."""
        if not isinstance(numbers, list):
            raise TypeError("Input must be a list")
        result = []
        for item in numbers:
            if item not in result:
                result.append(item)
        return result

    # 11. Factorial using recursion
    def factorial_recursive(self, number: int) -> int:
        """Calculate factorial recursively; reject negative integers."""
        if not isinstance(number, int) or isinstance(number, bool):
            raise TypeError("Input must be an integer")
        if number < 0:
            raise ValueError("Factorial is not defined for negative integers")
        if number in (0, 1):
            return 1
        return number * self.factorial_recursive(number - 1)

    # 12. Count each character
    def character_counts(self, text: str) -> dict:
        """Build and return a dictionary containing each character frequency."""
        counts = {}
        for char in text:
            if char in counts:
                counts[char] += 1
            else:
                counts[char] = 1
        return counts
    # 13. Check whether two given strings are anagrams of each other.
    def are_anagrams(self, first: str, second: str) -> bool:
        """Check whether two strings contain the same alphanumeric characters, ignoring case."""
        if not isinstance(first, str) or not isinstance(second, str):
            raise TypeError("Both inputs must be strings")
        normalize = lambda value: sorted(char.lower() for char in value if char.isalnum())
        return normalize(first) == normalize(second)

    # 14. Fibonacci sequence, iterative
    def fibonacci(self, count: int) -> list[int]:
        """Return the requested number of Fibonacci terms using iteration."""
        if not isinstance(count, int) or isinstance(count, bool):
            raise TypeError("Count must be an integer")
        if count < 0:
            raise ValueError("Count cannot be negative")
        sequence = []
        first, second = 0, 1
        for _ in range(count):
            sequence.append(first)
            first, second = second, first + second
        return sequence

    # 15. Check leap year
    def is_leap_year(self, year: int) -> bool:
        """Determine whether a positive year is a leap year."""
        if not isinstance(year, int) or isinstance(year, bool):
            raise TypeError("Year must be an integer")
        if year <= 0:
            raise ValueError("Year must be positive")
        return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

    # 16. Calculate power without **
    def power(self, base: int | float, exponent: int) -> int | float:
        """Calculate an integer power by repeated multiplication, without **."""
        if not isinstance(base, (int, float)) or isinstance(base, bool):
            raise TypeError("Base must be a number")
        if not isinstance(exponent, int) or isinstance(exponent, bool):
            raise TypeError("Exponent must be an integer")
        if base == 0 and exponent < 0:
            raise ValueError("Zero cannot have a negative exponent")
        result = 1
        for _ in range(abs(exponent)):
            result *= base
        return result if exponent >= 0 else 1 / result

    # 17. Return even numbers from a list
    def even_numbers(self, numbers: list[int]) -> list[int]:
        """Return all even integers from the input list."""
        if not isinstance(numbers, list):
            raise TypeError("Input must be a list")
        if any(not isinstance(item, int) or isinstance(item, bool) for item in numbers):
            raise TypeError("All list items must be integers")
        return [item for item in numbers if item % 2 == 0]

    # 18. Binary search in a sorted list
    def binary_search(self, numbers: list, target) -> int:
        """Find a target in an ascending sorted list and return its index, or -1."""
        if not isinstance(numbers, list):
            raise TypeError("Input must be a list")
        if any(numbers[i] > numbers[i + 1] for i in range(len(numbers) - 1)):
            raise ValueError("List must be sorted in ascending order")
        left, right = 0, len(numbers) - 1
        while left <= right:
            middle = (left + right) // 2
            if numbers[middle] == target:
                return middle
            if numbers[middle] < target:
                left = middle + 1
            else:
                right = middle - 1
        return -1

    # 19. Reverse word order without split() or join()
    def reverse_words(self, sentence: str) -> str:
        """Reverse word order without using split() or join()."""
        if not isinstance(sentence, str):
            raise TypeError("Input must be a string")
        words, current = [], ""
        for char in sentence:
            if char.isspace():
                if current:
                    words.append(current)
                    current = ""
            else:
                current += char
        if current:
            words.append(current)
        result = ""
        for word in words:
            result = word if not result else word + " " + result
        return result

    # 20. GCD using a loop
    def gcd(self, first: int, second: int) -> int:
        """Calculate the greatest common divisor using the Euclidean algorithm."""
        if not isinstance(first, int) or not isinstance(second, int):
            raise TypeError("Both inputs must be integers")
        first, second = abs(first), abs(second)
        while second:
            first, second = second, first % second
        return first

    # 21. GCD using recursion
    def gcd_recursive(self, first: int, second: int) -> int:
        """Calculate the greatest common divisor recursively."""
        if not isinstance(first, int) or not isinstance(second, int):
            raise TypeError("Both inputs must be integers")
        first, second = abs(first), abs(second)
        if second == 0:
            return first
        return self.gcd_recursive(second, first % second)

    # 22. Decimal to binary without bin()
    def decimal_to_binary(self, number: int) -> str:
        """Convert an integer to a binary string without bin()."""
        if not isinstance(number, int) or isinstance(number, bool):
            raise TypeError("Input must be an integer")
        if number == 0:
            return "0"
        sign = "-" if number < 0 else ""
        number = abs(number)
        bits = ""
        while number > 0:
            bits = str(number % 2) + bits
            number //= 2
        return sign + bits

    # 23. List intersection without set
    def list_intersection(self, first: list, second: list) -> list:
        """Return common list items without using set, preserving order and uniqueness."""
        if not isinstance(first, list) or not isinstance(second, list):
            raise TypeError("Both inputs must be lists")
        result = []
        for item in first:
            if item in second and item not in result:
                result.append(item)
        return result

    # 24. Remove all whitespace
    def remove_whitespace(self, text: str) -> str:
        """Remove all whitespace characters from a string."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        return "".join(char for char in text if not char.isspace())

    # 25. Sum a list recursively
    def recursive_sum(self, numbers: list) -> int | float:
        """Return the sum of list items using recursion."""
        if not isinstance(numbers, list):
            raise TypeError("Input must be a list")
        if not numbers:
            return 0
        return numbers[0] + self.recursive_sum(numbers[1:])

    # 26. Sort a list using bubble sort
    def sort_list(self, nums: list) -> list:
        """Sort a list in place using bubble sort and return it."""
        n = len(nums)
        for i in range(n):
            for j in range(0, n - i - 1):
                if nums[j] > nums[j + 1]:
                    nums[j], nums[j + 1] = nums[j + 1], nums[j]
        return nums

    # 27. Merge two sorted lists into one sorted list.
    def merge_sorted_lists(self, first: list, second: list) -> list:
        """Merge two ascending sorted lists into one ascending list."""
        if not isinstance(first, list) or not isinstance(second, list):
            raise TypeError("Both inputs must be lists")
        if any(first[i] > first[i + 1] for i in range(len(first) - 1)):
            raise ValueError("First list must be sorted")
        if any(second[i] > second[i + 1] for i in range(len(second) - 1)):
            raise ValueError("Second list must be sorted")
        result, i, j = [], 0, 0
        while i < len(first) and j < len(second):
            if first[i] <= second[j]:
                result.append(first[i])
                i += 1
            else:
                result.append(second[j])
                j += 1
        result.extend(first[i:])
        result.extend(second[j:])
        return result

    # 28. Check if a list is sorted ascending
    def is_sorted(self, numbers: list) -> bool:
        """Check whether a list is sorted in ascending order."""
        if not isinstance(numbers, list):
            raise TypeError("Input must be a list")
        return all(numbers[i] <= numbers[i + 1] for i in range(len(numbers) - 1))

    # 29. Word frequencies in a text file
    def word_frequencies_file(self, filename: str) -> dict[str, int]:
        """Read a text file and return a dictionary of word frequencies."""
        if not isinstance(filename, str):
            raise TypeError("Filename must be a string")
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read().lower()
        words = []
        current = ""
        for char in text:
            if char.isalnum() or char == "'":
                current += char
            elif current:
                words.append(current)
                current = ""
        if current:
            words.append(current)
        frequencies = {}
        for word in words:
            frequencies[word] = frequencies.get(word, 0) + 1
        return frequencies

    # 30. Find missing number from 1..n
    def missing_number(self, numbers: list[int]) -> int:
        """Find the missing number from the expected sequence 1..n."""
        if not isinstance(numbers, list):
            raise TypeError("Input must be a list")
        if any(not isinstance(item, int) or isinstance(item, bool) for item in numbers):
            raise TypeError("All items must be integers")
        n = len(numbers) + 1
        expected = n * (n + 1) // 2
        return expected - sum(numbers)

    # 31. Sum squares of first n natural numbers
    def sum_squares(self, n: int) -> int:
        """Function to return sum of squares of natural numbers from 1 to n."""

        if isinstance(n, bool) or not isinstance(n, int):
            raise TypeError("n must be an integer, not a boolean.")

        if n < 1:
            raise ValueError("n must be a positive number.")

        total = n * (n + 1) * (2 * n + 1) // 6
        return total

    # 32. Reverse the digits of a given integer while preserving its sign.
    def reverse_integer(self, number: int) -> int:
        """Reverse the digits of an integer while preserving its sign."""
        if not isinstance(number, int) or isinstance(number, bool):
            raise TypeError("Input must be an integer")
        sign = -1 if number < 0 else 1
        return sign * int(str(abs(number))[::-1])

    # 33. Stack using a list
    def stack_operations(self, actions: list[tuple]) -> list:
        """Run push, pop, peek, and is_empty operations on a stack."""
        if not isinstance(actions, list):
            raise TypeError("Actions must be a list")
        stack, outputs = [], []
        for action in actions:
            if not isinstance(action, tuple) or not action:
                raise ValueError("Each action must be a non-empty tuple")
            command = action[0].lower()
            if command == "push" and len(action) == 2:
                stack.append(action[1])
                outputs.append(list(stack))
            elif command == "pop" and len(action) == 1:
                outputs.append(stack.pop() if stack else None)
            elif command == "peek" and len(action) == 1:
                outputs.append(stack[-1] if stack else None)
            elif command == "is_empty" and len(action) == 1:
                outputs.append(not stack)
            else:
                raise ValueError(f"Invalid stack action: {action}")
        return outputs

    # 34. Find the longest word in a sentence
    def longest_word(self, text: str) -> list:
        """Return all words tied for the greatest length in a sentence."""
        import string
        pattern = str.maketrans("", "", string.punctuation)
        clean_data = text.lower().translate(pattern)
        words_list = clean_data.split()
        words_count_dict = {}
        for word in words_list:
            words_count_dict[word] = len(word)
        if not words_count_dict:
            return []
        max_length = max(words_count_dict.values())
        return [word for word, length in words_count_dict.items() if length == max_length]

    # 35. Check whether a given number is a power of 2.
    def is_power_of_two(self, n: int):
        """Function to check whether the given number is a power of two."""
        if not isinstance(n, int):
            raise TypeError("Input must be an integer")
        if n > 0 and (n & (n - 1)) == 0:
            return True, n.bit_length() - 1
        return False, None

    # 36. Flatten a nested list into a single-level list using recursion.
    def flatten_list(self, nested: list) -> list:
        """Flatten nested lists recursively into a single list."""
        if not isinstance(nested, list):
            raise TypeError("Input must be a list")
        result = []
        for item in nested:
            if isinstance(item, list):
                result.extend(self.flatten_list(item))
            else:
                result.append(item)
        return result

    # 37. Find pairs with a target sum
    def pairs_with_sum(self, numbers: list, target: int | float) -> list[tuple]:
        """Return unique pairs of list values whose sum equals the target."""
        if not isinstance(numbers, list):
            raise TypeError("Input must be a list")
        result = []
        for i in range(len(numbers)):
            for j in range(i + 1, len(numbers)):
                pair = (numbers[i], numbers[j])
                if numbers[i] + numbers[j] == target and pair not in result:
                    result.append(pair)
        return result

    # 38. Convert list of 2-item tuples to dictionary
    def tuples_to_dict(self, pairs: list[tuple]) -> dict:
        """Convert a list of two-item tuples into a dictionary."""
        if not isinstance(pairs, list):
            raise TypeError("Input must be a list")
        result = {}
        for pair in pairs:
            if not isinstance(pair, tuple) or len(pair) != 2:
                raise ValueError("Every item must be a 2-item tuple")
            result[pair[0]] = pair[1]
        return result

    # 39. Queue using a list
    def queue_operations(self, actions: list[tuple]) -> list:
        """Run enqueue, dequeue, front, and is_empty operations on a queue."""
        if not isinstance(actions, list):
            raise TypeError("Actions must be a list")
        queue, outputs = [], []
        for action in actions:
            if not isinstance(action, tuple) or not action:
                raise ValueError("Each action must be a non-empty tuple")
            command = action[0].lower()
            if command == "enqueue" and len(action) == 2:
                queue.append(action[1])
                outputs.append(list(queue))
            elif command == "dequeue" and len(action) == 1:
                outputs.append(queue.pop(0) if queue else None)
            elif command == "front" and len(action) == 1:
                outputs.append(queue[0] if queue else None)
            elif command == "is_empty" and len(action) == 1:
                outputs.append(not queue)
            else:
                raise ValueError(f"Invalid queue action: {action}")
        return outputs

    # 40. Median of a list
    def median(self, num_list: list):
        """Sort the supplied list and return its median value."""
        if not isinstance(num_list, list):
            raise TypeError("Input must be list")
        if len(num_list) == 0:
            raise ValueError("list cannot be empty")
        for num in num_list:
            if not isinstance(num, (int, float)):
                raise ValueError("items in list must be an integer or float")
        num_list.sort()
        list_length = len(num_list)
        mid = list_length // 2
        if list_length % 2 != 0:
            return num_list[mid]
        else:
            return (num_list[mid - 1] + num_list[mid]) / 2

    # 41. Sort a dictionary by its values in ascending order.
    def sort_dict_by_value(self, d: dict) -> dict:
        """Return a dictionary whose items are sorted by value."""
        return dict(sorted(d.items(), key=lambda x: x[1]))

    # 42. Calculate the Least Common Multiple (LCM) of two given integers.
    def lcm(self, a: int, b: int) -> int:
        """Calculate the least common multiple of two integers."""
        if a == 0 or b == 0:
            return 0
        return abs(a * b) // self.gcd(a, b)

   # 43. Convert a given binary number into its decimal equivalent.
    def binary_to_decimal(self, binary: str) -> int:
        """Convert a binary string into its decimal integer value."""

        if not binary:
             raise ValueError("Binary number cannot be empty.")

        if any(digit not in "01" for digit in binary):
            raise ValueError("Invalid binary number. Only 0 and 1 are allowed.")

        decimal = 0
        power = 0

        for digit in binary[::-1]:
           decimal += int(digit) * (2 ** power)
           power += 1

        return decimal
    # 44. Swap two numbers without using a third variable.
    def swap(self, a: int, b: int) -> tuple:
        """Return two values in swapped order."""
        a, b = b, a
        return a, b

    # 45. Find unique common elements present in all three given lists.
    def common_three_lists(self, first: list, second: list, third: list) -> list:
        """Return unique items that appear in all three lists."""
        if not all(isinstance(value, list) for value in (first, second, third)):
            raise TypeError("All inputs must be lists")
        result = []
        for item in first:
            if item in second and item in third and item not in result:
                result.append(item)
        return result

    # 46. Remove the nth occurrence of a character (n is 1-based)
    def remove_nth_occurrence(self, text: str, char: str, n: int) -> str:
        """Remove the nth occurrence of a character; occurrence numbering starts at 1."""
        if n <= 0:
            return text
        count = 0
        result = ""
        for ch in text:
            if ch == char:
                count += 1
                if count == n:
                    continue
            result += ch
        return result

    # 47. Find the first character that appears only once in a given string. Return None if no such character exists.
    def first_non_repeating(self, text: str):
        """Return the first character that occurs exactly once, or None."""
        for char in text:
            if text.count(char) == 1:
                return char
        return None

    # 48. Check whether a given string contains only digit characters.
    def only_digits(self, text: str) -> bool:
        """Check whether a string contains only digit characters."""
        return text.isdigit()

    # 49. Check whether a given number is an Armstrong number.
    def is_armstrong(self, n: int) -> bool:
        """Check whether a number equals the sum of its digits raised to digit-count power."""
        digits = str(n)
        power = len(digits)
        total = sum(int(digit) ** power for digit in digits)
        return total == n

    # 50. Reverse a given list in place using the two-pointer technique without creating an extra list.
    def reverse_list_in_place(self, nums: list) -> list:
        """Reverse the list in place using two pointers and return it."""
        left = 0
        right = len(nums) - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
        return nums
    # 51. Check whether all elements of a candidate list appear in the same order within the main list The elements do not need to be consecutive.

    def is_subsequence(self, main_list: list, candidate: list) -> bool:
        """Check whether candidate items occur in order within the main list."""
        i = 0
        j = 0
        while i < len(main_list) and j < len(candidate):
            if main_list[i] == candidate[j]:
                j += 1
            i += 1
        return j == len(candidate)
    # 52. Generate all possible subsets of a given list, including the empty subset and the original list.
    def all_subsets(self, nums: list) -> list:
        """Generate and return all subsets of the input list."""
        result = [[]]
        for num in nums:
            for subset in result.copy():
                result.append(subset + [num])
        return result


class Queue:
    def __init__(self):
        """Initialize an empty queue."""
        self.queue=[]

    def is_empty(self):
        """Return True when the queue contains no items."""
        return len(self.queue)==0

    def enqueue(self,value):
        """Add a value to the back of the queue and display the updated queue."""
        self.queue.append(value)
        print(f" successfully {value} enqueue. Queue is {self.queue}")

    def dequeue(self):
        """Remove an item using the original user-written queue implementation."""
        if self.is_empty():
            print("Queue is empty")
        else:
            remove=self.queue.pop(0)
            print(f"{remove} is dequeue. Queue is {self.queue}")
    def peek(self):
        """Display the front item without removing it."""
        if self.is_empty():
            print("Queue is empty")
        else:
            print(f" front element: {self.queue[0]}")


def run_queue_example():
    """Run the interactive queue example using the Queue class."""
    q=Queue()
    values=input("Enter queue values separated by spaces: ").split()
    for value in values:
        q.enqueue(value)
    q.peek()
    q.dequeue()
    q.dequeue()
    q.dequeue()
    return q.is_empty()

def read_numbers(prompt: str) -> list[float]:
    """Read numbers separated by spaces. Raises ValueError for invalid input."""
    raw = input(prompt).strip()
    if not raw:
        return []
    try:
        return [float(part) for part in raw.split()]
    except ValueError as exc:
        raise ValueError("Please enter numbers separated by spaces.") from exc


def display_menu() -> None:
    """Display the numbered menu of all 52 practice programs."""
    print("\n========== PYTHON PRACTICE MENU ==========")
    questions = [
        "Reverse string", "Largest list element", "Check prime", "Primes from 100 to 200",
        "Factorial", "Palindrome", "Count vowels", "Second-largest distinct number",
        "Sum digits", "Remove duplicates (keep order)", "Recursive factorial", "Character counts",
        "Anagram check", "Fibonacci sequence", "Leap year", "Power without **",
        "Even numbers in list", "Binary search", "Reverse word order (no split/join)",
        "GCD", "Recursive GCD", "Decimal to binary (no bin)", "List intersection (no set)",
        "Remove whitespace", "Recursive list sum", "Sort list", "Merge sorted lists",
        "Check list sorted", "Word frequencies in text file", "Missing number from 1..n",
        "Sum squares of first n natural numbers", "Reverse integer", "Stack operations",
        "Longest word", "Power of two", "Flatten nested list", "Pairs with target sum",
        "List of tuples to dictionary", "Queue operations", "Median", "Sort dictionary by value",
        "LCM", "Binary to decimal", "Swap two values", "Common elements in 3 lists",
        "Remove nth character occurrence", "First non-repeating character", "Only digits check",
        "Armstrong number", "Reverse list in place", "Subsequence check", "All subsets",
    ]
    for index, question in enumerate(questions, start=1):
        print(f"{index:2}. {question}")
    print(" 0. Exit")
    print("==========================================")


def main() -> None:
    """Run the menu loop and handle invalid input and runtime exceptions."""
    obj = PythonQuestions()
    actions = {
        1: lambda: obj.reverse_str(input("Enter a string: ")),
        2: lambda: obj.largest(read_numbers("Enter numbers separated by spaces: ")),
        3: lambda: obj.is_prime(int(input("Enter an integer: "))),
        4: lambda: obj.primes_100_200(),
        5: lambda: obj.factorial(int(input("Enter a non-negative integer: "))),
        6: lambda: obj.is_palindrome(input("Enter text: ")),
        7: lambda: obj.count_vowels(input("Enter text: ")),
        8: lambda: obj.second_largest(read_numbers("Enter numbers separated by spaces: ")),
        9: lambda: obj.sum_digits(int(input("Enter an integer: "))),
        10: lambda: obj.remove_duplicates(read_numbers("Enter numbers separated by spaces: ")),
        11: lambda: obj.factorial_recursive(int(input("Enter a non-negative integer: "))),
        12: lambda: obj.character_counts(input("Enter text: ")),
        13: lambda: obj.are_anagrams(input("Enter first string: "), input("Enter second string: ")),
        14: lambda: obj.fibonacci(int(input("How many terms? "))),
        15: lambda: obj.is_leap_year(int(input("Enter year: "))),
        16: lambda: obj.power(float(input("Enter base: ")), int(input("Enter integer exponent: "))),
        17: lambda: obj.even_numbers([int(x) for x in input("Enter integers separated by spaces: ").split()]),
        18: lambda: obj.binary_search(read_numbers("Enter sorted numbers: "), float(input("Enter target: "))),
        19: lambda: obj.reverse_words(input("Enter a sentence: ")),
        20: lambda: obj.gcd(int(input("Enter first integer: ")), int(input("Enter second integer: "))),
        21: lambda: obj.gcd_recursive(int(input("Enter first integer: ")), int(input("Enter second integer: "))),
        22: lambda: obj.decimal_to_binary(int(input("Enter an integer: "))),
        23: lambda: obj.list_intersection(read_numbers("Enter first list: "), read_numbers("Enter second list: ")),
        24: lambda: obj.remove_whitespace(input("Enter text: ")),
        25: lambda: obj.recursive_sum(read_numbers("Enter numbers: ")),
        26: lambda: obj.sort_list(read_numbers("Enter numbers: ")),
        27: lambda: obj.merge_sorted_lists(read_numbers("Enter first sorted list: "), read_numbers("Enter second sorted list: ")),
        28: lambda: obj.is_sorted(read_numbers("Enter numbers: ")),
        29: lambda: obj.word_frequencies_file(input("Enter text file path: ").strip()),
        30: lambda: obj.missing_number([int(x) for x in input("Enter numbers from 1..n with one missing: ").split()]),
        31: lambda: obj.sum_squares(int(input("Enter n: "))),
        32: lambda: obj.reverse_integer(int(input("Enter an integer: "))),
        33: lambda: obj.stack_operations( [("push", x) for x in input("Enter initial stack values separated by spaces: ").split()] + [("peek",), ("pop",), ("peek",), ("is_empty",)]),
        34: lambda: obj.longest_word(input("Enter a sentence: ")),
        35: lambda: obj.is_power_of_two(int(input("Enter an integer: "))),
        36: lambda: obj.flatten_list(ast.literal_eval(input("Enter a nested list, e.g. [1, [2, 3]]: "))),
        37: lambda: obj.pairs_with_sum(read_numbers("Enter numbers: "), float(input("Enter target sum: "))),
        38: lambda: obj.tuples_to_dict(ast.literal_eval(input("Enter list of tuples, e.g. [('a', 1), ('b', 2)]: "))),
        39: lambda: run_queue_example(),
        40: lambda: obj.median(read_numbers("Enter numbers: ")),
        41: lambda: obj.sort_dict_by_value(ast.literal_eval(input("Enter dictionary, e.g. {'a': 3, 'b': 1}: "))),
        42: lambda: obj.lcm(int(input("Enter first integer: ")), int(input("Enter second integer: "))),
        43: lambda: obj.binary_to_decimal(input("Enter a binary string: ").strip()),
        44: lambda: obj.swap(input("Enter first value: "), input("Enter second value: ")),
        45: lambda: obj.common_three_lists(read_numbers("Enter first list: "), read_numbers("Enter second list: "), read_numbers("Enter third list: ")),
        46: lambda: obj.remove_nth_occurrence(input("Enter text: "), input("Character to remove: "), int(input("Which occurrence (starting at 1)? "))),
        47: lambda: obj.first_non_repeating(input("Enter text: ")),
        48: lambda: obj.only_digits(input("Enter a string: ")),
        49: lambda: obj.is_armstrong(int(input("Enter a non-negative integer: "))),
        50: lambda: obj.reverse_list_in_place(read_numbers("Enter numbers: ")),
        51: lambda: obj.is_subsequence(input("Enter list values separated by spaces: ").split(), input("Enter candidate subsequence values separated by spaces: ").split()),
        52: lambda: obj.all_subsets(input("Enter list values separated by spaces: ").split()),
    }

    display_menu()
    while True:
        try:
            choice = int(input("Choose a question number (0-52): "))
            if choice == 0:
                print("Good luck with your practice!")
                break
            if choice not in actions:
                print("Please choose a number from 0 to 52.")
                continue
            result = actions[choice]()
            print("Result:", result)
        except (TypeError, ValueError, ZeroDivisionError, RecursionError, OSError, SyntaxError) as exc:
            print(f"Input or runtime error: {exc}")
        except Exception as exc:
            print(f"Unexpected error: {exc}")


if __name__ == "__main__":
    main()
