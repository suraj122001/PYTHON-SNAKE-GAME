from turtle import Turtle,Screen

# from rough import segments

screen=Screen()
screen.listen()
SET_POSITION=[(0,0),(-20,0),(-40,0)]
MOVE_SEGMENT=20
UP=90
DOWN=270
RIGHT=0
LEFT=180
class Snake:
    def __init__(self):
        self.segments=[]
        self.create_snake()
        self.head=self.segments[0]
    def create_snake(self):
        for position in SET_POSITION:
            self.add_segment(position)
    # start stop step
    def move(self):
        for sna in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[sna - 1].xcor()
            new_y = self.segments[sna - 1].ycor()
            self.segments[sna].goto(new_x, new_y)
        self.head.forward(MOVE_SEGMENT)

    def add_segment(self,position):
        new_turtle = Turtle(shape="square")
        new_turtle.color("blue")
        new_turtle.penup()
        new_turtle.goto(position)
        self.segments.append(new_turtle)

    def extend(self):
        self.add_segment(self.segments[-1].position())
    def reset(self):
        for seg in  self.segments:
            seg.goto(1000, 1000)
        self.segments.clear()
        self.create_snake()
        self.head = self.segments[0]


    def up(self):
        # self.segments[0].left(90)
        # heading = self.segments[0].heading(90)
        if self.head.heading() != DOWN:
           self.head.setheading(90)
    def down(self):
         # self.segments[0].right(90)
        # heading = self.segments[0].heading(270)
         if self.head.heading() != UP:
            self.head.setheading(270)
    def right(self):
        # self.segments[0].right(0)
        # heading = self.segments[0].heading(0)
        if self.head.heading() != LEFT:
            self.head.setheading(0)
    def left(self):
        # self.segments[0].right(180)
        # heading = self.segments[0].heading(180)
        if self.head.heading() != RIGHT:
            self.head.setheading(180)


