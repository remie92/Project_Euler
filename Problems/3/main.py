#Prime factor

prime_number=600851475143

def is_prime(number_to_check):
    for i in range(2,number_to_check-1):
        if (number_to_check%i==0):
            return False
    return True



def get_next_prime(old_prime):
    new_prime=old_prime+2
    if (old_prime==2):
        new_prime=3
    while (is_prime(new_prime)==False):
        new_prime+=2
    return new_prime
    

current_prime_factor=2

while True:
    if(prime_number%current_prime_factor==0):
        prime_number//=current_prime_factor
    else:
        current_prime_factor=get_next_prime(current_prime_factor)

    if(prime_number==1):
        break

print("Answer:",current_prime_factor)