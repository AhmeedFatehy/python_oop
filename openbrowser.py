import webbrowser
from random import randint

links = [
    "https://www.google.com",
    "https://getbootstrap.com/docs/5.0/getting-started/introduction/",
    "https://teams.microsoft.com/v2/"
    ]

webbrowser.open(links[randint(0, len(links)-1)])
