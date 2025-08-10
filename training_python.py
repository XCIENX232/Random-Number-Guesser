#Case 1
def first_word(text: str) -> str:
    words = text.split()
    return words[0]


print("Example:")
print(first_word("Hello world"))

# These "asserts" are used for self-checking
assert first_word("Hello world") == "Hello"
assert first_word("a word") == "a"
assert first_word("greeting from CheckiO Planet") == "greeting"
assert first_word("hi") == "hi"

print("The mission is done! Click 'Check Solution' to earn rewards!")
#Case 2
def is_even(num: int) -> bool:
    return num%2 == 0
    


print("Example:")
print(is_even(3))

# These "asserts" are used for self-checking
assert is_even(2) == True
assert is_even(5) == False
assert is_even(0) == True

print("The mission is done! Click 'Check Solution' to earn rewards!")
#Case 3
def is_acceptable_password(password: str) -> bool:
    return len(password) > 6


if __name__ == '__main__':
    print("Example:")
    print(is_acceptable_password('short'))

    # These "asserts" are used for self-checking and not for an auto-testing
    assert is_acceptable_password('short') == False
    assert is_acceptable_password('muchlonger') == True
    assert is_acceptable_password('ashort') == False
    print("Coding complete? Click 'Check' to earn cool rewards!")
#Case 4
def number_length(value: int) -> int:
    value = str(value)
    return len(value)
    


print("Example:")
print(number_length(10))
#Case 5
def sum_numbers(text: str) -> int:
    result = [int(i) for i in text.split() if i.isdigit()]
   
    return sum(int(i) for i in text.split() if i.isdigit())


print("Example:")
print(sum_numbers("hi i have 2 apples"))
#Case 6
def end_zeros(a: int) -> int:
    return len(str(a)) - len(str(a).strip('0'))


print("Example:")
print(end_zeros(100))
#Case 7
def checkio(data: list[int]) -> int | float:

    items = sorted(data)
    ind, rem = divmod(len(items), 2)
    median = ((items[ind - 1] + items[ind]) / 2, items[ind])[rem]

    return median
#Case 7 (Other method)
def checkio(data: list[int]) -> int | float:
    import statistics
    median_point = statistics.median(data)
    return median_point
#Case 7 (Third way)
def checkio(data: list[int]) -> int | float:

    data.sort()
    half = len(data) // 2

    return (data[half] + data[~half]) / 2
#Case 8
def prime_number(n: int):
    flag = 1
    i = 2
    while i<=n/2:
        if n%i == 0:
            return 'The number is not prime'
            break
        i+=1
    return 'The number is prime'
print(prime_number(6))
