def find_armstrong_numbers(start,end):
    armstrong_numbers =[]
    for num in range(start,end+1):
        order = len(str(num))
        sum_of_powers = sum(int(digit)**order for digit in str(num))
        if num == sum_of_powers:
            armstrong_numbers.append(num)

    return armstrong_numbers;

start = int(input("enter the starting number:"))
end = int(input("enter the ending number:"))

armstrong_numbers = find_armstrong_numbers(start,end)
print(f"Armstrong number between{start} and {end}:{armstrong_numbers}")
