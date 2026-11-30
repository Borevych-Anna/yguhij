from decorators import capitalize_decorator

def get_greeting(name):
    return f"хАЙ, {name}))"


def get_status_message():
    return "вСЕ ГУД"

get_greeting = capitalize_decorator(get_greeting)
get_status_message = capitalize_decorator(get_status_message)

def main():
    print(get_greeting())
    print(get_status_message())

if __name__ == "__main__":
    main()
