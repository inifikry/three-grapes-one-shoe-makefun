import os

LINE = "Sorry, I was ready at eight, then my toddler hid one shoe and demanded a ransom of three grapes to reveal where."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
