import gc
import sys

class TestObject:
    def __init__(self):
        pass

def oldin_obektlar_soni():
    return len(gc.get_objects())

def keyin_obektlar_soni():
    return len(gc.get_objects())

def main():
    obektlar_soni_oldin = oldin_obektlar_soni()
    print(f"Oldin obektlar soni: {obektlar_soni_oldin}")

    for i in range(100000):
        TestObject()

    obektlar_soni_keyin = keyin_obektlar_soni()
    print(f"Keyin obektlar soni: {obektlar_soni_keyin}")

    if obektlar_soni_keyin > obektlar_soni_oldin:
        print("Xotira oqimi bor!")
    else:
        print("Xotira oqimi yo'q!")

    print(f"Xotira oqimi: {sys.getsizeof(gc.get_objects())}")

if __name__ == "__main__":
    main()
