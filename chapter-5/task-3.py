from pyfiglet import figlet_format
from colorama import init, Fore

init(autoreset=True)

art = figlet_format("HELLO")
print(Fore.CYAN + art)