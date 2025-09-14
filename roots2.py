
a = int(input("give e number:"))
b = int(input("give a number:"))
c = int(input("give a number:"))

root1 = input(0)
root2 = input(0)
d= (b**2) - (4*a*c)
root1 = (-b + (d**(0.5)))/2*a
root2 = (-b - (d**(0.5)))/2*a

print(f"roots:,({root1},{root2})")