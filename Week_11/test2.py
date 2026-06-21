import traceback
import time
import csv
import logging
from contextlib import contextmanager

try:
    x = 10 / 0
except  ZeroDivisionError as e:
    print("Error: Division by Zero", e)
    print("Error:", e)

try:
    user_input = input("Enter a number: ")
    number = int(user_input)
    print(f"You entered: {number}")
except ValueError:
    print("That's not a valid number!")

try:
    num = int(input("Enter a number: "))
    denom = int(input("Enter a denominator: "))
    result = num / denom
    print(f"The result is: {result}")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
except ValueError:
    print("Error: Please enter a valid integer.")

try:
    num = int(input("Enter a number: "))
    denom = int(input("Enter a denominator: "))
    result = num / denom
    print(f"The result is: {result}")
except (ValueError, ZeroDivisionError):
    print("Error Occured.")

try:
    with open("number.txt", 'r') as file:
        number = int(file.read().strip())
except FileNotFoundError:
    print("File not found. Please create 'number.txt' with a number")
    exit(1)
except ValueError:
    print("Error: File does not contain a valid number.")
else:
    print(f"File read successfully. {number}")
    exit(1)

try:
    file = open("number.txt", 'r')
    content = file.read()
    number = int(content.strip())
except FileNotFoundError:
    print("File not found. Please ensure the file exists")
except ValueError:
    print("Invalid number format. Please ensure the file has a number")
else:
    print("The number is: ", number)
finally:
    try:
        file.close()
        print("File closed successfully.")
    except NameError:
        print("File was never opened, so it cannot be closed")

try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise ValueError("You must be at least 18 years old.")
except ValueError as e:
    print(f"Error: {e}")
else:
    print("Access granted.")

class InsufficientFundsError(Exception):
    pass

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(f"Cannot withdraw {amount:.2f}. Current balance is {self.balance}")
        self.balance -= amount
        return self.balance

try:
    account = BankAccount(100)
    print(f"Initial balance: {account.balance: .2f}")
    account.withdraw(50)
except InsufficientFundsError as e:
    print(f"Error: {e}")
else:
    print(f"Withdrawal successful. New balance: {account.balance:.2f}")

@contextmanager
def timer(description):
    start = time.time()
    try:
        yield
    except Exception as e:
        print(f"Error in {description}: {e}")
    finally:
        elapsed = time.time() - start
        print(f"{description} took {elapsed:.2f} seconds")

try:
    with timer("Division Operations"):
        result = 10 / 0
except ZeroDivisionError as e:
    print(f"Caught error: {e}")

with timer("Successful Operation"):
    total = sum(range(1000000))
    print(f"Total: {total}")

try:
    user_input = input("Enter a number: ")
    result = 10 / int(user_input)
    print(f"Result: {result}")
except:
    print("Something went wrong!")

logging.basicConfig(
    filename = 'app.log',
    level = logging.INFO,
    format = "%(asctime)s = %(levelname)s - $(message)s",
)

def process_csv(file_path):
    try:
        with open(file_path, "r") as file:
            reader = csv.reader(file)
            header = next(reader)
            total = 0
            for row in reader:
                if len(row) < 2:
                    raise ValueError(f"Invalid row format: {row}")
                value = float(row[1])
                total += value
        logging.info(f"Successfully processed {file_path}. Total: {total}")
        return total
    except FileNotFoundError:
        logging.error(f"File not found: {file_path}")
        raise
    except ValueError as e:
        logging.error(f"Value error: {e}")
        raise
    finally:
        logging.info(f"Finished processing {file_path}")

try:
    with open("data2.csv", "w") as f:
        f.write("name, amount\n item1, 10 \n item2, 20 \n item3, 30")
    total = process_csv("data2.csv")
    print(f"Total amount: {total:.2f}")
except Exception as e:
    print(f"An error occurred: {e}")
    logging.error(f"An error occurred: {e}")

try:
    with open("nofile.txt", "r") as file:
        content = file.read()
except FileNotFoundError as e:
    print(f"Error message: {str(e)}")
    print(f"Error arguments: {e.args}")
    print(f"error number: {e.errno}")
    print(f"stack trace:")
    traceback.print_exc()