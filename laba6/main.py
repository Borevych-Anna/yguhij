from decorators import capitalize_decorator


@capitalize_decorator
def get_greeting(name):
    return f"ХАЙ, {name}"


def main():
    print(get_greeting("Втулвуд"))


if __name__ == "__main__":
    main()
