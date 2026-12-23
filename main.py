n = int(input("Enter the number whose sum you want to find: "))
#print("numbers from {0} to {1} are: ".format(n,1))
sum = 0
for i in range(1,n+1):
    sum = sum+i
    print("\nSum =",sum)