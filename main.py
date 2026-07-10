from ui.user_interface import user_interface
import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="In game identifier")

    parser.add_argument(
        "-n", "--name", metavar="name", required=True, help="The name of the player"
    )

    args = parser.parse_args()
    ui = user_interface(args.name)
    ui()
