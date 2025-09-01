import os
import time

print("Welcome to the GYM membership manager")

class Member:
    def __init__(self, first_name, last_name, membership_id, membership_status):
        self.first_name = first_name
        self.last_name = last_name
        self.membership_id = membership_id
        self.membership_status = membership_status
    
    def display(self) :
        print(f"First name : {self.first_name}")
        print(f"Last name : {self.last_name}")
        print(f"Membership ID : {self.membership_id}")
        print(f"Membership Status : {self.membership_status}")
        print("-"*20)

members = []

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def create_user():
    first_name = input("Enter first name : ")
    last_name = input("Enter last name : ")
    membership_id = input("Enter membership ID : ")
    membership_status = input("Enter membership status : ")
    
    if not membership_status :
        membership_status = "inactive"
    return Member(first_name, last_name, membership_id, membership_status)

def search_member(members_list):
    search_method = input("""Search by :
                          
1. Membership ID
2. First Name
3. Membership Status

Enter your choice : """)
    
    found = []
    if search_method == '1' :
        member_id = input("Enter the Membership to search : ")
        for each_member in members_list :
            if each_member.membership_id == member_id :
                found.append(each_member)
                break
    elif search_method == '2' :
        first_name = input("Enter the First name to search : ")
        for each_member in members_list :
            if each_member.first_name == first_name :
                found.append(each_member)
    elif search_method == '3' :
        membership_status = input("Enter the status to search : ")
        for each_member in members_list :
            if each_member.membership_status.lower() == membership_status.lower() :
                found.append(each_member)
    else :
        print("Invalid search method!")
    if found :
        print("Memebrs found : ")
        for founded_member in found :
            founded_member.display()
    else :
        print("No members found")

def choose_action() :
    action = input("""What would you like to do ?

1. Add a member
2. Display all members
3. Search for a member
4. Exit

Enter your choice : """)
    return action

while True :
    user_action = choose_action()

    if user_action == '1' :
        members.append(create_user())
        print("Member added successfully!")
        time.sleep(2)

    elif user_action == '2' :
        if members :
            print("Displaying members...")
            time.sleep(1)
            for each_member in members :
                each_member.display()
            time.sleep(5)
        else :
            print("No members to display")
            time.sleep(2)
        
    elif user_action == '3' :
        search_member(members)
    elif user_action == '4' :
        print("Exitin....")
        time.sleep(1)
        break
    else :
        print("Invalid choice, please enter a valid choice")
    
    clear_screen()