from login import login_user

def main():
    print("Welcome to Online Booking Portal")
    username = input("Enter username: ")
    password = input("Enter password: ")
    print(login_user(username, password))

if __name__ == "__main__":
    main()
