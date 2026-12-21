def insert_number() -> None:
    numbers = [1,3,5,9,12]

    index = 0

    numbers.append(None) #Works at runtime. Ignore error.

    for i in range(len(numbers) - 1, index, -1):
        numbers[i], numbers[i-1] = numbers[i-1], numbers[i]
        

    numbers[index] = 4

    print(numbers)


def move_number_to_right() -> None:
    numbers = [1,3,5,9,12]

    number_index = 1
    move_element = 3

    print(f"Original list: {numbers}")

    for i in range(number_index, move_element):
        numbers[i], numbers[i+1] = numbers[i+1], numbers[i]

    print(f"New list: {numbers}")

def move_number_to_left() -> None:
    numbers = [1,3,5,9,12]
    
    number_index = 4
    move_element = 0
    print(f"Original list: {numbers}")

    for i in range(number_index, move_element, -1):
        numbers[i], numbers[i-1] = numbers[i-1], numbers[i]

    print(f"New list: {numbers}")


def rotate_numbers() -> None:
    numbers = [1,3,5,9,12]
    k = 2
    
    #UNFINISHED.

    #for i in range(len(numbers) - 1, (len(numbers) - 1) - k, -1):
        # 12 -> index 0, 1 moves up, everything goes up
        # [12, 1, 3, 5, 9]
        #for j in range(numbers, k):
        #for j in range(k + 1):
        #numbers[i], numbers[j + 1] = numbers[j], numbers[]
        #pass


def modulo_operand() -> None:
    # % operator returns remainder after division

    # print(17 % 5) -> 5 fits into 15 three times, leaving a remainder of [ 2 ]
    # 10 % 3 = 1
    # 12 % 4 = 0
    # 19 % 5 = 4

    #When working with positive integers, x % n always produces a number between 0 and n - 1

    numbers = [10,20,30,40,50]

    for i in range(12):
        print(numbers[i % len(numbers)])

modulo_operand()
