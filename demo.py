print("demo.py is running. My __name__ is:", __name__)

def greet():
    return "Hello from demo!"

if __name__ == "__main__":
    print("Test: running demo.py directly →", greet())