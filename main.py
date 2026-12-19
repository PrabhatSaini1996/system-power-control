
import platform
import subprocess


def shut_down_system():
    operating_system = platform.system()

    try:
        if operating_system == "Windows":
            subprocess.run(["shutdown", "/s", "/t", "0"], check=True)

        elif operating_system in ["Linux", "Darwin"]:
            subprocess.run(["sudo", "shutdown", "-h", "now"], check=True)

        else:
            print("Unsupported operating system.")

    except subprocess.CalledProcessError:
        print("Unable to shut down. Please check administrator permissions.")

    except FileNotFoundError:
        print("Required system command was not found.")

    except OSError as error:
        print(f"System error: {error}")


def restart_system():
    operating_system = platform.system()

    try:
        if operating_system == "Windows":
            subprocess.run(["shutdown", "/r", "/t", "0"], check=True)

        elif operating_system in ["Linux", "Darwin"]:
            subprocess.run(["sudo", "shutdown", "-r", "now"], check=True)

        else:
            print("Unsupported operating system.")

    except subprocess.CalledProcessError:
        print("Unable to restart. Please check administrator permissions.")

    except FileNotFoundError:
        print("Required system command was not found.")

    except OSError as error:
        print(f"System error: {error}")


def confirm_action(action):
    while True:
        confirmation = input(
            f"\nAre you sure you want to {action}?\n"
            "Enter Y to confirm or N to cancel: "
        ).strip().lower()

        if confirmation in ["y", "yes"]:
            return True

        elif confirmation in ["n", "no"]:
            print(f"{action.capitalize()} cancelled.")
            return False

        else:
            print("Invalid selection. Please enter Y or N.")


def main():

    print("\n====================================")
    print("         SYSTEM POWER CONTROL")
    print("====================================")
    print("1. Restart Computer")
    print("2. Shut Down Computer")
    print("3. Exit")
    print("====================================")

    user_choice = input("Enter your choice: ").strip().lower()

    if user_choice in ["1", "restart"]:
        if confirm_action("restart"):
            restart_system()

    elif user_choice in ["2", "shutdown", "shut down"]:
        if confirm_action("shut down"):
            shut_down_system()

    elif user_choice in ["3", "exit"]:
        print("\nThank you for using System Power Control!")

    else:
        print("\nInvalid selection. Please try again.")


if __name__ == "__main__":
    main()
