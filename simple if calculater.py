#example1

num1 = int(input('entered number: '))

num2 = int(input('entered number: '))

operaters = input('give operaters: ')


if operaters == '+':
    print(f'add the numbers',{num1+num2})
elif operaters == '-':
    print(f'sub the numbers',{num1-num2})    
else:
    print(f"multi the numbers",{num1*num2})   