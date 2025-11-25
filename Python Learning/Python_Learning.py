import json

dataDirectory = 'playerdata.json'

def add_player(dictionary):
    name = input("Player name: ")
    nationality = input("Player nationality: ")
    players = dictionary["players"]
    players.append({"name" : name, "nation" : nationality, "wins" : 0, "losses" : 0})




class Player:
    def __init__(self, name, nation, wins, losses):
        self.name = name
        self.nation = nation
        self.wins = wins
        self.losses = losses


p1 = Player("Jeff", "English", 15, 10)
p2 = Player("Bob", "German", 22, 16)
p3 = Player("Ted", "Sudanese", 1, 5)
p4 = Player("Shanon", "French", 2, 22)

dataDictionary = {}

info = [{"stuff" : "things", "other" : 1}]
##print(json.dumps(dataDictionary))

##with open('playerdata.json', 'w', encoding='utf-8') as f:
##    json.dump(dataDictionary, f, ensure_ascii=False, indent=4)

with open(dataDirectory) as f:
    dataDictionary = json.load(f)
    print(dataDictionary)

appOpen = True
while appOpen == True:
    print("Welcome!")
    print("Close app?")
    userInput = input("Y or N: ")
    
    if userInput == "Y":
        with open(dataDirectory, 'w', encoding='utf-8') as f:
            json.dump(dataDictionary, f, ensure_ascii=False, indent=4)
        appOpen = False
        break

    print("You're still here!")
    print("Add a new player?")
    userInput = input("Y or N: ")

    if userInput == "Y":
        add_player(dataDictionary)

    print(dataDictionary)