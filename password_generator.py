import random
import string
def password_generator(length):
    charactr=string.ascii_letters + string.digits +string.punctuation
    password=''.join(random.choice(charactr) for _ in range(length))
    return password
print("welcome! to a password_generator")
try:
     length=int(input("enter the pasword length:"))
     if length<4:
      print("Password length should be at least 4 characters.")
     else:
        print("Your Generated Password is:", password_generator(length))
except ValueError:

     print("Please enter a valid number!")        