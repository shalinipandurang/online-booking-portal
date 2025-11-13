from payment import process_payment

def main():
    print("Welcome to Online Booking Portal")
    amount = input("Enter payment amount: ")
    print(process_payment(amount))

if __name__ == "__main__":
    main()
