#Reverse order

n = int(input("Enter the value of n: "))
if n > 1 :
	print ("numbers from {0} to {1} are: ".format(n,1))
else : 
	print ("Enter number more than 1")
	n = int(input("Enter the value of n: "))

for i in range(n,0,-1):
	print (i)