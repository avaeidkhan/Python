
math = int(input('marks:'))
science = int(input('marks:')) 
english = int(input('marks:'))

totalmarks = math+science+english

average = totalmarks/3
percentage = (totalmarks/300)*100

grade = ""

if percentage > 90:
    grade = 'A+'
elif percentage > 80:    
    grade = 'A'
elif percentage >70:
    grade = 'B'
else:
    grade = 'pass'        
print(f'total_marks:',{totalmarks},{average},{percentage},{grade})



#example2

x = input('')

y = x.lower()

a = x.count('a')
e = x.count('e') 
i = x.count('i')
o = x.count('o')
u = x.count('u')

print(f'numbers of vowels: ,{a+e+i+o+u}')
