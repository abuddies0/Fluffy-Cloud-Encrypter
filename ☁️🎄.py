# Sadly the great Python gods have not allowed me to use ☁️ or 🎄 as variable or function names.
# I am incredibly disappointed in their lack of consideration of my aspirations.
import sys


def main():
    args = sys.argv
    if (len(args) < 1):
        print("usage: python ☁️🎄.py mode<encrypt|decrypt>")
        return
    
    # User input mode
    if (len(args) == 1):
        pass

    # File read mode
    elif (len(args) == 2):
        pass

    # Too many arguments passed
    else:
        print("usage: python ☁️🎄.py mode<encrypt|decrypt> (optional)file_name")
        return


if __name__ == '__main__':
    main()