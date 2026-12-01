#Fibonacci sequency
#For all the terms that don't exceed 4 million, sum all even terms

max_term=4_000_000

term1=1
term2=2
term1_is_old=True

sum=2 #Start at 2, since term 2 needs to be counted too.

while True:

    new_term=term1+term2
    if (new_term>max_term):
        break
    if(term1_is_old):
        term1=new_term
    else:
        term2=new_term

    if (new_term%2==0):
        sum=sum+new_term

    term1_is_old = not term1_is_old

print("Answer:",sum)