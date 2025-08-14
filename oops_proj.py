class Chatbook:
    def __init__(self):
        self.username=""
        self.password=""
        self.loggedin=False
        self.menu()

    def menu(self):
        user_input=input("""Welcome to Chatbook !. How would you like to proceed :
                            1.Press 1 to signup
                            2.Press 2 to login
                            3.Press 3 to write a post
                            4.Press 4 to message a friend
                            5.Press any other key to exit
                            
                            -> : """)

        if user_input == "1":
            self.signup()
        elif user_input == "2":
            self.signin()
        elif user_input == "3":
            self.my_post()
        elif user_input == "4":
            self.send_msg()
        else:
            pass

    def signup(self):
        email=input("enter your email here ->")
        pwd=input("enter your password here ->")
        self.username=email
        self.password=pwd
        print("You have signed up successfully")
        print("\n")
        self.menu()

    def signin(self):
        if self.username=="" and  self.password == "":
            print("Please signup first by pressing 1 in the main menu")
        else:
            uname = input("Enter your username here ->")
            pwd = input("Enter your password here ->")
            if self.username == uname and self.password == pwd:
                self.loggedin = True
                print("You have logged in successfully")
            else:
                print("Please input correct credentials")
        print("\n")
        self.menu()

    def my_post(self):
        if self.loggedin == True:
            txt = input("Enter your post here ->")
            print(f"\nFollowing content has been posted -> {txt}")
        else:
            print("You need to signin first to post something")
        print("\n")
        self.menu()

    def send_msg(self):
        if self.loggedin == True:
            txt = input("Enter your message here ->")
            frnd = input("Whom to send this msg ->")
            print(f"\nYour message has been sent to {frnd}")
        else:
            print("You need to signin first to post something")
        print("\n")
        self.menu()

obj=Chatbook()