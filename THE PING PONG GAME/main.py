from turtle import Screen,Turtle
from paddle import Rectangle
from ball import Ball
from score import Score
import time

screen=Screen()
screen.title("ping pong")
screen.setup(width=800,height=600)
screen.bgcolor("black")

screen.tracer(0)

ball=Ball()
score=Score()
screen.listen()
paddle_r=Rectangle((350,0))
paddle_l=Rectangle((-350,0))
screen.onkey(key="w",fun=paddle_r.go_up)
screen.onkey(key="s",fun=paddle_r.go_down)
screen.onkey(key="Up",fun=paddle_l.go_up)
screen.onkey(key="Down",fun=paddle_l.go_down)

is_on=True
while is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    if ball.distance(paddle_r) < 50 and ball.xcor()>320 or ball.distance(paddle_l) < 50 and ball.xcor()<-320:
        ball.bounce_x()
    if ball.xcor() >380 :
        ball.reset_position()
        score.score_1()
    if ball.xcor() <-380:
        ball.reset_position()
        score.score_2()











screen.exitonclick()