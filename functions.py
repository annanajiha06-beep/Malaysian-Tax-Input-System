
import pandas as pd
import os

# ==========================================
# FILE CONFIGURATION
# ==========================================

USER_FILE = "users.csv"
TAX_FILE = "tax_records.csv"
YEAR_OF_ASSESSMENT = 2026

TAX_COLUMNS = [
    "User ID",
    "Test Case ID",
    "Year of Assessment",
    "Annual Income",
    "Total Tax Relief",
    "Chargeable Income",
    "Tax Before Rebate",
    "Tax Rebate",
    "Final Tax Payable"
]


# ==========================================
# FUNCTION 1: USER REGISTRATION
# ==========================================

def register_user(user_id, ic_number):
    """Register a new user."""

    if not user_id.strip():
        return False, "User ID cannot be empty."

    if not ic_number.isdigit() or len(ic_number) != 12:
        return False, "Invalid IC number. IC must contain 12 digits."

    if os.path.exists(USER_FILE):
        users_df = pd.read_csv(USER_FILE, dtype=str)

        if user_id in users_df["User ID"].values:
            return False, "User ID already registered."

    new_user = {
        "User ID": user_id,
        "IC Number": ic_number
    }

    users_df = pd.DataFrame([new_user])

    if os.path.exists(USER_FILE):
        users_df.to_csv(
            USER_FILE,
            mode="a",
            header=False,
            index=False
        )
    else:
        users_df.to_csv(USER_FILE, index=False)

    return True, "Registration successful!"


# ==========================================
# FUNCTION 2: USER LOGIN
# ==========================================

def login_user(user_id, password):
    """Authenticate registered user."""

    if not os.path.exists(USER_FILE):
        return False

    users_df = pd.read_csv(USER_FILE, dtype=str)

    for _, user in users_df.iterrows():

        correct_password = user["IC Number"][-4:]

        if user["User ID"] == user_id:
            return correct_password == password

    return False


# ==========================================
# FUNCTION 3: TAX CALCULATION
# ==========================================

def calculate_tax(annual_income, tax_relief):
    """Calculate Malaysian resident income tax for YA 2026."""

    chargeable_income = max(0, annual_income - tax_relief)

    # Progressive tax bands
    tax_bands = [
        (5000, 0.00),
        (15000, 0.01),
        (15000, 0.03),
        (15000, 0.06),
        (20000, 0.11),
        (30000, 0.19),
        (300000, 0.25),
        (200000, 0.26),
        (1400000, 0.28),
        (float("inf"), 0.30)
    ]

    remaining_income = chargeable_income
    tax_before_rebate = 0

    for band_limit, rate in tax_bands:

        taxable_amount = min(remaining_income, band_limit)

        tax_before_rebate += taxable_amount * rate
        remaining_income -= taxable_amount

        if remaining_income <= 0:
            break

    # Individual tax rebate
    if chargeable_income <= 35000:
        tax_rebate = 400
    else:
        tax_rebate = 0

    final_tax = max(0, tax_before_rebate - tax_rebate)

    results = {
        "Annual Income": annual_income,
        "Total Tax Relief": tax_relief,
        "Chargeable Income": chargeable_income,
        "Tax Before Rebate": tax_before_rebate,
        "Tax Rebate": tax_rebate,
        "Final Tax Payable": final_tax
    }

    return results


# ==========================================
# FUNCTION 4: LOAD TAX RECORDS
# ==========================================

def load_tax_records():
    """Load existing tax records from CSV."""

    if os.path.exists(TAX_FILE):

        tax_df = pd.read_csv(TAX_FILE)

        # Add any missing required columns
        for column in TAX_COLUMNS:
            if column not in tax_df.columns:
                tax_df[column] = ""

        return tax_df[TAX_COLUMNS]

    return pd.DataFrame(columns=TAX_COLUMNS)


# ==========================================
# FUNCTION 5: SAVE INDIVIDUAL TAX RECORD
# ==========================================

def save_tax_record(user_id, annual_income, tax_relief):
    """Save an individual user's tax calculation."""

    results = calculate_tax(annual_income, tax_relief)

    new_record = {
        "User ID": user_id,
        "Test Case ID": "",
        "Year of Assessment": YEAR_OF_ASSESSMENT,
        "Annual Income": results["Annual Income"],
        "Total Tax Relief": results["Total Tax Relief"],
        "Chargeable Income": results["Chargeable Income"],
        "Tax Before Rebate": results["Tax Before Rebate"],
        "Tax Rebate": results["Tax Rebate"],
        "Final Tax Payable": results["Final Tax Payable"]
    }

    tax_df = load_tax_records()

    tax_df = pd.concat(
        [tax_df, pd.DataFrame([new_record])],
        ignore_index=True
    )

    tax_df.to_csv(TAX_FILE, index=False)

    return results


# ==========================================
# FUNCTION 6: GENERATE FIVE TEST CASES
# ==========================================

def save_test_cases():
    """Calculate and save all five assignment test cases."""

    test_cases = [
        {"Test Case": "T01", "Annual Income": 9000, "Tax Relief": 9000},
        {"Test Case": "T02", "Annual Income": 40000, "Tax Relief": 9000},
        {"Test Case": "T03", "Annual Income": 65000, "Tax Relief": 14000},
        {"Test Case": "T04", "Annual Income": 120000, "Tax Relief": 18000},
        {"Test Case": "T05", "Annual Income": 83000, "Tax Relief": 12000}
    ]

    tax_records = []

    # Process each test case
    for case in test_cases:

        result = calculate_tax(
            case["Annual Income"],
            case["Tax Relief"]
        )

        record = {
            "User ID": "SYSTEM_TEST",
            "Test Case ID": case["Test Case"],
            "Year of Assessment": YEAR_OF_ASSESSMENT,
            **result
        }

        tax_records.append(record)

    # Convert list of dictionaries into DataFrame
    test_df = pd.DataFrame(tax_records, columns=TAX_COLUMNS)

    # Load existing records
    tax_df = load_tax_records()

    # Replace previous copies of these test cases only
    test_ids = ["T01", "T02", "T03", "T04", "T05"]

    tax_df = tax_df[
        ~(
            (tax_df["User ID"] == "SYSTEM_TEST") &
            (tax_df["Test Case ID"].isin(test_ids))
        )
    ]

    # Add updated test cases without deleting individual records
    tax_df = pd.concat(
        [tax_df, test_df],
        ignore_index=True
    )

    # Save all records
    tax_df.to_csv(TAX_FILE, index=False)

    print("\nAll five test cases saved successfully!")

    return test_df


# ==========================================
# FUNCTION 7: RETRIEVE TAX RECORDS
# ==========================================

def retrieve_tax_records():
    """Retrieve and display saved tax records."""

    if os.path.exists(TAX_FILE):

        tax_df = load_tax_records()

        if tax_df.empty:
            print("No tax records found.")
            return None

        print("\n========== SAVED TAX RECORDS ==========")

        print(tax_df.to_string(index=False))

        return tax_df

    else:
        print("No tax records found.")
        return None
