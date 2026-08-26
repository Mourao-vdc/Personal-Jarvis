from core.brain import JarvisBrain
from ui.indicators import StatusIndicator

def main():
    indicator = StatusIndicator()
    jarvis = JarvisBrain(status_callback=indicator.show)

    print("=" * 50)
    print("JARVIS ONLINE") 
    print("Write 'exit' to close.")
    print("=" * 50)

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ["exit", "quit", "shutdown", "goodbye"]:
                print("JARVIS: See you soon boss.")
                break

            try:
                answer = jarvis.ask(user_input)
                indicator.success()
                print(f"JARVIS: {answer}")

            except Exception:
                indicator.error()
                raise

        except KeyboardInterrupt:
            print("\n\nJARVIS: See you soon boss.")
            break

        except Exception as error:
            print(f"\nError: {error}")

if __name__ == "__main__":
    main()
