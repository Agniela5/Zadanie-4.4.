"""# Kalkulator dla 2 liczb

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s"
)

def main():
    operation = input(
        "Podaj działanie, posługując się odpowiednią liczbą: "
        "1 Dodawanie, 2 Odejmowanie, 3 Mnożenie, 4 Dzielenie: "
    )

    a = float(input("Podaj składnik 1. "))
    b = float(input("Podaj składnik 2. "))

    if operation == "1":
        logging.info("Dodaję %.2f i %.2f", a, b)
        result = a + b

    elif operation == "2":
        logging.info("Odejmuję %.2f i %.2f", a, b)
        result = a - b

    elif operation == "3":
        logging.info("Mnożę %.2f i %.2f", a, b)
        result = a * b

    elif operation == "4":
        logging.info("Dzielę %.2f i %.2f", a, b)
        result = a / b

    else:
        print("Nieznane działanie")
        return

    print(f"Wynik to {result:.2f}")

if __name__ == "__main__":
    main()

"""

# Kalkulator z dodatkowymi opcjami:
# Sprawdzaj, czy podana wartość na pewno jest liczbą.
# W wypadku mnożenia i dodawania daj użytkownikowi możliwość wpisania większej 
# ilości argumentów niż tylko dwa, np. możesz dodać do siebie trzy i więcej liczb.

import logging

logging.basicConfig(level=logging.INFO, format="%(message)s")

def get_numbers():
    numbers = []
    while True:
        value = input("Podaj liczbę (ENTER aby zakończyć): ")
        if value == "":
            break
        try:
            numbers.append(float(value))
        except ValueError:
            print("To nie jest liczba, spróbuj ponownie.")
    return numbers

def main():
    operation = input(
        "Podaj działanie, posługując się odpowiednią liczbą: "
        "1 Dodawanie, 2 Odejmowanie, 3 Mnożenie, 4 Dzielenie: "
    )

    # Dodawanie i mnożenie – wiele argumentów
    if operation in ("1", "3"):
        numbers = get_numbers()

        if len(numbers) < 2:
            print("Podaj co najmniej dwie liczby.")
            return

        if operation == "1":
            logging.info("Dodaję %s", " + ".join(f"{n:.2f}" for n in numbers))
            result = sum(numbers)

        else:
            logging.info("Mnożę %s", " * ".join(f"{n:.2f}" for n in numbers))
            result = 1
            for n in numbers:
                result *= n

    # Odejmowanie i dzielenie – tylko 2 argumenty
    else:
        try:
            a = float(input("Podaj składnik 1. "))
            b = float(input("Podaj składnik 2. "))
        except ValueError:
            print("Podano nieprawidłową liczbę.")
            return

        if operation == "2":
            logging.info("Odejmuję %.2f i %.2f", a, b)
            result = a - b

        elif operation == "4":
            logging.info("Dzielę %.2f i %.2f", a, b)
            result = a / b

        else:
            print("Nieznane działanie.")
            return

    print(f"Wynik to {result:.2f}")

if __name__ == "__main__":
    main()

