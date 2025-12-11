import mysql.connector
from mysql.connector import Error


DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',      # default empty in XAMPP
    'database': 'banking_db'
}

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)



def create_account(name, balance):
    try:
        conn = get_connection()
        cur = conn.cursor()
        sql = "INSERT INTO accounts (name, balance) VALUES (%s, %s)"
        cur.execute(sql, (name, balance))
        conn.commit()
        print("\nAccount Created Successfully!")
        print("Your Account Number:", cur.lastrowid)
    except Error as e:
        print("Error:", e)
    finally:
        cur.close()
        conn.close()


def deposit(acc_no, amount):
    try:
        conn = get_connection()
        cur = conn.cursor()

        # update balance
        cur.execute("UPDATE accounts SET balance = balance + %s WHERE acc_no = %s",
                    (amount, acc_no))

        # add transaction
        cur.execute("INSERT INTO transactions (acc_no, type, amount) VALUES (%s, %s, %s)",
                    (acc_no, "Deposit", amount))

        conn.commit()
        print("\nAmount Deposited Successfully!")
    except Error as e:
        print("Error:", e)
    finally:
        cur.close()
        conn.close()



def withdraw(acc_no, amount):
    try:
        conn = get_connection()
        cur = conn.cursor()

        # check balance
        cur.execute("SELECT balance FROM accounts WHERE acc_no=%s", (acc_no,))
        bal = cur.fetchone()

        if bal is None:
            print("\nAccount Not Found!")
            return

        if bal[0] < amount:
            print("\nInsufficient Balance!")
            return

        # update remaining balance
        cur.execute("UPDATE accounts SET balance = balance - %s WHERE acc_no = %s",
                    (amount, acc_no))

        # add transaction
        cur.execute("INSERT INTO transactions (acc_no, type, amount) VALUES (%s, %s, %s)",
                    (acc_no, "Withdraw", amount))

        conn.commit()
        print("\nAmount Withdrawn Successfully!")
    except Error as e:
        print("Error:", e)
    finally:
        cur.close()
        conn.close()



def view_balance(acc_no):
    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT name, balance FROM accounts WHERE acc_no=%s", (acc_no,))
        row = cur.fetchone()

        if row:
            print("\nAccount Holder:", row[0])
            print("Current Balance:", row[1])
        else:
            print("\nAccount Not Found!")
    except Error as e:
        print("Error:", e)
    finally:
        cur.close()
        conn.close()



def transaction_history(acc_no):
    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("SELECT type, amount, date FROM transactions WHERE acc_no=%s", (acc_no,))
        rows = cur.fetchall()

        if rows:
            print("\nTransaction History:")
            for t in rows:
                print(f"{t[0]} - Rs.{t[1]} on {t[2]}")
        else:
            print("\nNo Transactions Found!")
    except Error as e:
        print("Error:", e)
    finally:
        cur.close()
        conn.close()



def main():
    while True:
        print("\n========== BANKING SYSTEM ==========")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. View Balance")
        print("5. Transaction History")
        print("6. Exit")

        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            name = input("Enter Name: ")
            bal = float(input("Enter Initial Balance: "))
            create_account(name, bal)

        elif choice == 2:
            acc = int(input("Enter Account Number: "))
            amt = float(input("Enter Deposit Amount: "))
            deposit(acc, amt)

        elif choice == 3:
            acc = int(input("Enter Account Number: "))
            amt = float(input("Enter Withdraw Amount: "))
            withdraw(acc, amt)

        elif choice == 4:
            acc = int(input("Enter Account Number: "))
            view_balance(acc)

        elif choice == 5:
            acc = int(input("Enter Account Number: "))
            transaction_history(acc)

        elif choice == 6:
            print("\nThank you for using the Banking System!")
            break

        else:
            print("\nInvalid Choice! Try Again.")


if __name__ == "__main__":
    main()
