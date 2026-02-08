from turtle import Turtle
ALIGNMENT="center"
FONT="Arial", 20, "normal"

with open("data.txt") as file:
    value = file.read()

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.high_score=int(value)
        self.penup()
        self.hideturtle()
        self.color("green")
        self.goto(0,270)
        self.update_scoreboard()
    def update_scoreboard(self):
        self.clear()
        self.write(arg=f"score = {self.score} : high score {self.high_score}", align=ALIGNMENT, font=FONT)
    def reset(self):
        if self.score > self.high_score:
            self.high_score=self.score
            with open("data.txt",mode="w") as file:
               file.write(f"{self.high_score}")
        self.score=0
        self.update_scoreboard()
    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write(arg="GAME OVER", align=ALIGNMENT, font=(FONT))


    def increasescore(self):
            self.score+=1
            self.update_scoreboard()

