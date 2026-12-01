import requests
while True:
    options = input("Type 1 to look up a game, or 2 to exit: ").lower().strip()
    if options == "1":
        game = input("Which game are you looking for? ").lower().strip()
        url = f"https://store.steampowered.com/api/storesearch/?term={game}&l=spanish&cc=MX"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            if data["items"]:
                first_game = data["items"][0]
                if "price" in first_game:
                    print(f'Price: {first_game["price"]["final"] / 100} MXN')
                else:
                    print("Price: free (or not listed) :D")
            else:
                print("Game not found.")
        else:
            print("Could not connect to Steam.")
    elif options == "2":
        break
    else:
        print("Invalid option. Please type 1 or 2.")