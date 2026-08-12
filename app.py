# Job Application Tracker
# CLI prototype


def main():
    """
    Main program loop.

    TODO:
    - Create somewhere to store job applications.
    - Keep displaying the menu until the user chooses to exit.
    - Get the user's menu choice.
    - Call the appropriate function depending on their choice.
    """
    applications = []

    while True:
        display_menu()
        choice = input("\nChoose an option (x to exit): ")

        match choice:
            case "1":
                add_application(applications)
            case "2":
                view_applications(applications)
            case "3":
                update_application(applications)
            case "x":
                print("Exiting program. Goodbye!")
                break
            case _:
                print("Invalid choice, please enter 1, 2, 3, or x")
    

def display_menu():
    """
    Display the available actions.

    The menu should contain:
    1. Add application
    2. View applications
    3. Update application
    4. Exit
    """

    print("Job Application Tracker")
    print("1. Add application")
    print("2. View applications")
    print("3. Update application")
    print("4. Exit")


def add_application(applications):
    """
    Add a new job application.

    TODO:
    - Ask the user for:
        - Company
        - Position
        - Date applied
        - Status
    - Decide how those values should be grouped together
      to represent ONE application.
    - Add that application to `applications`.
    """

    print("Add your application:")
    company = input("What is the name of the company?: ")
    position = input("What is the position you applied for?: ")
    date = input("What is the date you applied? ")
    status = input("What is the status of this application?: ")

    application = {"company": company,
                    "position": position,
                    "date": date,
                    "status": status}
    applications.append(application)


def view_applications(applications):
    """
    Display all existing applications.

    TODO:
    - Consider what should happen if there are no applications.
    - Otherwise display each application in a readable format.
    """
    print(applications)


def update_application(applications):
    """
    Update an existing application's status.

    TODO:
    - Let the user identify which application they want to update.
    - Ask for the new status.
    - Change the appropriate application.
    - Think about what happens if their selection is invalid.
    """
    pass


if __name__ == "__main__":
    main()