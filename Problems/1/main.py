#All numbers that are multiples of 3 or 5.

#Find the sym of all the multiples of 3 or 5 below 1000
numbers_to_check_below=100000

sum=0

for number in range(1,numbers_to_check_below):
    if(number%3==0 or number%5==0):
        sum=sum+number

print("Answer:",sum)