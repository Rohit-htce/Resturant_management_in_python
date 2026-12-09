
from app.database.database import Data
from app.dashboard.admin import Admin
from app.dashboard.staff import Staff


class Login:

    def user_login(self):

        users = Data.read(Data.USER_PATH) or []

        while True:
            email = input("Enter Email: ").strip().lower()

            if not email:
                print("Email required")
                continue

            if email.count("@") != 1:
                print("Email must contain exactly one '@'")
                continue

            username, domain = email.split("@")

            if not username or not domain or "." not in domain:
                print("Invalid email format")
                continue

            break

        password = input("Enter Password: ")

        found = False

        for user in users:

            if user.get("email", "").lower() == email:
                found = True

                if user.get("status") != "active":
                    print("Account blocked")
                    return

                if user.get("password") != password:
                    print("Wrong password")
                    return

                print("\nLogin Successful")

                if user.get("role") == "admin":
                    print("Welcome Admin")
                    Admin().menu()

                elif user.get("role") == "staff":
                    print("Welcome Staff")
                    Staff().menu()

                else:
                    print("Invalid User Role")

                return

        if not found:
            print("User not found")  
            
