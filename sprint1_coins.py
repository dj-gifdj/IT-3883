VALUES = {"penny": 0.01, "pennies": 0.01, "nickel": 0.05, "nickels": 0.05,
          "dime": 0.10, "dimes": 0.10, "quarter": 0.25, "quarters": 0.25}

def convert(sentence):
    total = 0.0
    for part in sentence.split(" and "):
        qty, coin = part.split(" ")
        total += int(qty) * VALUES[coin]
    return "%.2f" % total

if __name__ == "__main__":
    print(convert(input("Enter coins: ")))