from my_module import greet,farewell


print("__name__=",__name__);

if __name__ == "__main__":
    # This code block will only execute when my_module.py is run directly.
    print("Running my_module.py directly...")
    greet("Alice")
    farewell("Bob")
else:
    # This code block will execute when my_module.py is imported.
    print("my_module.py is being imported.")

