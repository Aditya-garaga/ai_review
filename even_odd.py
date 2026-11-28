def check_odd(number):
    if number % 2 == 1:
        return True
    else:
        return False

num = 10
result = check_odd(num)

if result:
    print(f'{num} is Odd')
else:
    print(f'{num} is Even')