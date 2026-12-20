"""Format a number as Pakistani rupees with thousands separators."""


def format_pkr(amount):
    sign = "-" if amount < 0 else ""
    return f"{sign}PKR {abs(amount):,.0f}"


if __name__ == "__main__":
    print(format_pkr(261999))  # PKR 261,999
