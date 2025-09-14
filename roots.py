
temp=int(input("temperature :"))
celsius=temp
F=(celsius*(9/5)+32)
Fahrenhit=("celsius to fahrenhit:",F)
K=(273+celsius)
Kelvin=("celsius to kelvin:",K)
print(f"temp in fahrenhit{Fahrenhit}")
print(f"temp in kelvin{Kelvin}")


a = int(input("give e number:"))
b = int(input("give a number:"))
c = int(input("give a number:"))

root1 = input(0)
root2 = input(0)
d= (b**2) - (4*a*c)
root1 = (-b + (d**(0.5)))/2*a
root2 = (-b - (d**(0.5)))/2*a

print(f"roots:{roots1},{roots2}")