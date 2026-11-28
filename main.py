
# ==========================================
# MALAYSIAN TAX INPUT SYSTEM
# SQITK3073 - BUSINESS ANALYTICS PROGRAMMING
# YEAR OF ASSESSMENT 2026
# ==========================================

from functions import (
    register_user,
    login_user,
    calculate_tax,
    save_tax_record,
    save_test_cases,
    retrieve_tax_records
)


# ==========================================
# FUNCTION 1: USER REGISTRATION
# ==========================================

def user_registration():

    print("\n========== USER REGISTRATION ==========")

    user_id = input("Enter User ID: ").strip()
    ic_number = input("Enter 12-digit IC number: ")

    success, message = register_user(user_id, ic_number)

    print("\n" + message)


# ==========================================
# FUNCTION 2: USER LOGIN
# ==========================================

def user_login():

    print("\n========== USER LOGIN ==========")

    user_id = input("Enter User ID: ").strip()
    password = input("Enter password (last 4 digits of IC): ")

    if login_user(user_id, password):

        print("\nLogin successful!")
        print("Welcome to Malaysian Tax Input System.")

        return user_id

    else:

        print("\nInvalid User ID or password.")
        return None


# ==========================================
# FUNCTION 3: PERSONAL TAX CALCULATION
# ==========================================

def personal_tax_calculation(user_id):

    print("\n========== PERSONAL TAX CALCULATION ==========")

    try:

        annual_income = float(input("Enter Annual Income (RM): "))
        tax_relief = float(input("Enter Total Tax Relief (RM): "))

        if annual_income < 0 or tax_relief < 0:

            print("\nIncome and tax relief cannot be negative.")
            return

        # Calculate and save tax record
        results = save_tax_record(
            user_id,
            annual_income,
            tax_relief
        )

        print("\n========== TAX RESULTS ==========")

        for key, value in results.items():

            print(f"{key}: RM{value:,.2f}")

        print("\nTax record saved successfully!")

    except ValueError:

        print("\nInvalid input. Please enter numbers only.")


# ==========================================
# FUNCTION 4: GENERATE FIVE TEST CASES
# ==========================================

def generate_test_cases():

    print("\n========== GENERATE TEST CASES ==========")

    tax_df = save_test_cases()

    print("\n========== FIVE TEST CASE RESULTS ==========")

    print(tax_df.to_string(index=False))


# ==========================================
# FUNCTION 5: VIEW SAVED TAX RECORDS
# ==========================================

def view_tax_records():

    print("\n========== SAVED TAX RECORDS ==========")

    retrieve_tax_records()


# ==========================================
# FUNCTION 6: MAIN TAX MENU
# ==========================================

def tax_menu(user_id):

    while True:

        print("\n======================================")
        print("       MALAYSIAN TAX INPUT SYSTEM")
        print("======================================")

        print("1. Calculate Personal Tax")
        print("2. Generate Five Test Cases")
        print("3. View Saved Tax Records")
        print("4. Logout")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":

            personal_tax_calculation(user_id)

        elif choice == "2":

            generate_test_cases()

        elif choice == "3":

            view_tax_records()

        elif choice == "4":

            print("\nSuccessfully logged out.")
            break

        else:

            print("\nInvalid choice. Please select 1-4.")


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    while True:

        print("\n======================================")
        print("       MALAYSIAN TAX INPUT SYSTEM")
        print("======================================")

        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("\nEnter your choice (1-3): ")

        if choice == "1":

            user_registration()

        elif choice == "2":

            logged_in_user = user_login()

            if logged_in_user:
                tax_menu(logged_in_user)

        elif choice == "3":

            print("\nThank you for using Malaysian Tax Input System!")
            print("Program terminated.")
            break

        else:

            print("\nInvalid choice. Please select 1-3.")


# ==========================================
# EXECUTE PROGRAM
# ==========================================

if __name__ == "__main__":
    main()
