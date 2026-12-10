from decorators import capitalize_decorator

def get_greeting(name):
    return f"хАЙ, {name}))"

get_greeting = capitalize_decorator(get_greeting)

def main():
    print(get_greeting(Втулвуд))

if __name__ == "__main__":
    main()
