import time
import pyperclip
from collections import deque

def watch_clipboard(max_history=10, poll_interval=0.5):
    history = deque(maxlen=max_history)  # auto-drops oldest when full
    last = pyperclip.paste()

    print("Watching clipboard... (Ctrl+C to stop)\n")

    try:
        while True:
            current = pyperclip.paste()

            if current != last and current not in history:
                history.appendleft(current)
                last = current
                print(ff"[{len(history)}] {current[:60]}")

            time.sleep(poll_interval)

    except KeyboardInterrupt:
        show_menu(history)


def show_menu(history):
    print("\n--- Clipboard History ---")
    for i, item in enumerate(history, 1):
        print(ff"  {i}. {item[:60]}")

    choice = input("\nPaste which number? (Enter to skip): ")
    if choice.isdigit() and 1 <= int(choice) <= len(history):
        selected = history[int(choice) - 1]
        pyperclip.copy(selected)
        print(ff"Copied to clipboard: {selected[:60]}")


if __name__ == "__main__":
    watch_clipboard()