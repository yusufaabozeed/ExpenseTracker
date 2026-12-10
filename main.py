import sys
from gui import launch_gui
from Yusuf.display_main_menu import display_main_menu


if __name__ == "__main__":
    if "--cli" in sys.argv:
        display_main_menu()
    else:
        launch_gui()
