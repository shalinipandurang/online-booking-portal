from booking_history import view_history

def main():
    print("Welcome to Online Booking Portal")
    user_id = input("Enter your user ID: ")
    print(view_history(user_id))

if __name__ == "__main__":
    main()
