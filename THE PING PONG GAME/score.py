from turtle import Turtle
class Score(Turtle):
    def __init__(self):
        super().__init__()
        # self.shape("turtle")
        self.color("blue")
        self.penup()
        self.hideturtle()
        self.turtle1=0
        self.turtle2=0
        self.update_position()
    def update_position(self):
        self.clear()
        self.goto(0,260)
        self.write(arg=f"SCORE: {self.turtle1}:",align="center",font=("Arial", 20, "normal"))
        self.goto(80,260)
        self.write(arg=self.turtle2, align="center", font=("Arial", 20, "normal"))
    def score_1(self):
        self.turtle1 +=1
        self.update_position()
    def score_2(self):
        self.turtle2 +=1
        self.update_position()
