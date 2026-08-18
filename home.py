import time
def home():
    print('/033c')
print("Welcome to Diamond e-commerce firm !!!")
print("1. Check for balance")
print("2. Request for loan")
print("3. Make transfer transactions")
print("4. Freeze account")
print("5. Donate for charity")
print("6. Lodge a complain")
print("0. Quit")

try:
    value = int(input("").strip())
except ValueError:
    print("Please input a valid integer number")
    time.sleep(3)
    print('/033c')
    home()

if value not in [0, 1, 2, 3, 4, 5, 6]:
    print("Invalid number")
    time.sleep(3)
    print('/033c')
    home()

if value == 0:
    quit()

home()


