from database import init_db
from models import save_message, get_messages, clear_messages


def main():
    init_db()

    while True:
        text = input("> ")

        if text == "/view":
            messages = get_messages()
            print("\nStored messages:")
            for msg, ts in messages:
                print(f"{ts} - {msg}")
            print()

        elif text == "/clear":
            clear_messages()
            print("All messages deleted.")

        elif text == "/exit":
            break

        else:
            save_message(text)
            print("Message saved.")


if __name__ == "__main__":
    main()
