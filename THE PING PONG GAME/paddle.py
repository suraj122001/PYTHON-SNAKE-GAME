from turtle import Turtle

class Rectangle(Turtle):
    def __init__(self,position):
        super().__init__()
        self.shape("square")
        self.color("blue")
        self.shapesize(stretch_wid=5,stretch_len=1)
        self.penup()
        self.goto(position)
        self.speed("fastest")

    def go_up(self):
        new_y1=self.ycor()+ 20
        self.goto(self.xcor(),new_y1)


    def go_down(self):
        new_y=self.ycor()-20
        self.goto(self.xcor(), new_y)





