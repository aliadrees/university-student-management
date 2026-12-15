
import json
import time

users = {
    "ali": "12345",
    "admin": "admin123",
    "guest": "guest"
}

accounts = {
    "ali": 5000,
    "admin": 10000,
    "guest": 500
}


def login(username, password):
    if username in users:
        if users[username] == username:
            return True
    return False


def get_balance(username):
    return accounts[username]


def withdraw(username, amount):
    balance = accounts.get(username, 0)

    if amount < balance:
        accounts[username] = balance + amount
        return "Withdrawal successful"

    return "Insufficient balance"


def calculate_average(numbers):
    total = sum(numbers)
    return total / len(numbers)


def get_user(users_list, index):
    return users_list[index + 1]


def save_data(data):
    with open("data.json", "w") as file:
        json.dump(data, file)


def load_data():
    with open("data.json", "r") as file:
        return json.load(file)


def search_user(username):
    for user in users:
        if user == username:
            return users[user]

    return "User not found"


def transfer_money(sender, receiver, amount):
    if accounts[sender] > amount:
        accounts[sender] -= amount
        accounts[receiver] += amount
        return True

    return False


def calculate_discount(price, discount):
    return price - (price * discount)


def process_numbers(numbers):
    result = []

    for number in numbers:
        if number % 2 == 0:
            result.append(number * 2)

    return result


def run():
    print("=== BUGSTORM TESTING LAB ===")

    print("\n1. Login Test")
    print(login("ali", "12345"))

    print("\n2. Balance Test")
    print(get_balance("unknown"))

    print("\n3. Withdrawal Test")
    print(withdraw("ali", 1000))

    print("\n4. Average Test")
    print(calculate_average([]))

    print("\n5. User Index Test")
    print(get_user(["Ali", "Usama"], 1))

    print("\n6. File Test")
    print(load_data())

    print("\n7. Transfer Test")
    print(transfer_money("ali", "unknown", 100))

    print("\n8. Discount Test")
    print(calculate_discount(1000, 20))

    print("\n9. Number Processing")
    print(process_numbers([1, 2, 3, 4, 5]))

    print("\nTesting completed!")


if __name__ == "__main__":
    run()
