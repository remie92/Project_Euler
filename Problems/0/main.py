#A square number is the square of a positive integer.
#25 is a square number because 5*5. It is odd.

#Among the first 525_000 square numbers, what is the sum of all the odd squares?


#Facts:
#Odd square numbers always have odd children.

numbers_to_check=525_000

sum=0

odd_numbers_to_check=numbers_to_check//2

for i in range(odd_numbers_to_check):
    number=(i*2)+1
    square_number=number*number
    sum=sum+square_number

print("Answer:",sum)