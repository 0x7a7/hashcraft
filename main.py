
import io
import getpass

from source.engine import HashEngine
from source.file_handler import FileHandler
from source.password_handler import PasswordHandler
from source.display import Display


class HashCraft:

    @staticmethod
    def show_menu():

        print("\n")
        print("=" * 55)
        print("                  HASH CRAFT")
        print("=" * 55)

        print("1. Hash Text")
        print("2. Hash Password")
        print("3. Hash File / Image")
        print("4. Exit")

        print("=" * 55)

    @staticmethod
    def process_text():

        text = input("\nEnter text: ")

        if not text:
            print("\nInput cannot be empty.")
            return

        results = HashEngine.generate_hashes(
            io.BytesIO(text.encode("utf-8"))
        )

        Display.show_results(results)

    @staticmethod
    def process_password():

        password = getpass.getpass(
            "\nEnter password: "
        )

        try:
            results = PasswordHandler.process_password(password)
            Display.show_results(results)

        finally:
            del password

    @staticmethod
    def process_file():

        results = FileHandler.process_file()

        if results is not None:
            Display.show_results(results)

    @staticmethod
    def run():

        while True:

            HashCraft.show_menu()

            choice = input("\nSelect an option: ").strip()

            try:

                if choice == "1":

                    HashCraft.process_text()

                elif choice == "2":

                    HashCraft.process_password()

                elif choice == "3":

                    HashCraft.process_file()

                elif choice == "4":

                    print("\nThank you for using Hash Craft!")
                    print("Exiting application...\n")
                    break

                else:

                    print("\nInvalid selection. Please try again.")

            except (ValueError, OSError) as error:

                print(f"\nError: {error}")

            except KeyboardInterrupt:

                print("\n\nOperation interrupted by user.")

            except Exception as error:

                print(f"\nUnexpected error: {error}")


if __name__ == "__main__":

    HashCraft.run()
