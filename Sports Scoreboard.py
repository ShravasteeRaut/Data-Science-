class Sport:
    def __init__(self, player, score):
        self.player = player

        self.__score = 0

        self.set_score(score)

    def get_score(self):
        return self.__score
    
    def set_score(self, new_score):
        valid = type(new_score) is int and new_score >= 0
        if valid:
            self.__score = new_score
        else:
            print(f"Rejected {new_score!r}: a score is a whole number, 0 or more.")
        return valid
    
    def info(self):
        print(f"{self.player}: {self.get_score()} points")

    def play(self):
        print(f"{self.player} plays.")




class Baseball(Sport):

    def info(self):
        print(f"Baseball - {self.player}: {self.get_score()} runs")

    def play(self):
        print(f"{self.player} hits a home run!")




class Football(Sport):

    def info(self):
        print(f"Football - {self.player}: {self.get_score()} goals")

    def play(self):
        print(f"{self.player} scores a goal!")



class Basketball(Sport):

    def play(self):
        print(f"{self.player} shoots and scores a three-pointer!")


player = input("Baseball player name? ")
runs = int(input("Baseball runs? "))
scoreboard = [Baseball(player, runs), Football("Marco", 2), Basketball("Nina", 12)]
for sport in scoreboard:
    sport.info()
    sport.play()
baseball, football = scoreboard[0], scoreboard[1]

baseball.__score = 999
print("After baseball.__score = 999, get score() gives", baseball.get_score())
print("Attributes really stored:", sorted(vars(baseball)))
for value in [100, -5, "abc"]:
    baseball.set_score(value)
print("Final:", baseball.get_score(), "runs and", football.get_score(), "goals")
Sport("Nobody", -3).info()