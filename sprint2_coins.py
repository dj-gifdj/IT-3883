import re

CENTS = {"penny": 1, "pennies": 1, "nickel": 5, "nickels": 5,
         "dime": 10, "dimes": 10, "quarter": 25, "quarters": 25}

def convert(sentence):

    text = sentence.strip().lower()
    if not text:
        raise ValueError("Input is empty.")
    total_cents = 0
    for part in re.split(r"\s+and\s+", text):
        match = re.fullmatch(r"(\d+)\s+([a-z]+)", part.strip())
        if not match:
            raise ValueError("Cannot read '%s' (expected '<number> <coin>')." % part)
        qty, coin = int(match.group(1)), match.group(2)
        if coin not in CENTS:
            raise ValueError("Unknown denomination '%s'." % coin)
        total_cents += qty * CENTS[coin]
    return "%d.%02d" % divmod(total_cents, 100)

if __name__ == "__main__":
    try:
        print(convert(input("Enter coins: ")))
    except ValueError as err:
        print("Error:", err)