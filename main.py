from turtle import Turtle, Screen
from paddle import Paddle
from score import Score
from shape import Shape
import time

screen = Screen()
screen.bgcolor("black")
screen.setup(600, 700)
screen.title("Catching Game")
screen.tracer(0)

paddle = Paddle()
score = Score()
shape = Shape()


screen.listen()
screen.onkeypress(paddle.start_moving_right, "Right")
screen.onkeypress(paddle.start_moving_left, "Left")
screen.onkeyrelease(paddle.stop_moving_right, "Right")
screen.onkeyrelease(paddle.stop_moving_left, "Left")

game_on = True
shape_speed = 0.1
while game_on:
    try:
        screen.update() 
        time.sleep(shape_speed)
        paddle.move()
        shape.drop()

        if shape.distance(paddle) < 50 and shape.ycor() < -300:
            shap_type = shape.shape()
            shape_color = shape.color()[0]

            if shap_type == "turtle":
                if shape_color == "white":
                    game_on = False
                    score.gaame_over()
                else:
                    points = 5
                    score.increase_score(points)
            elif shap_type == "circle":
                points = 1
                score.increase_score(points)
            elif shap_type == "square":
                points = 2
                score.increase_score(points)
            elif shap_type == "triangle":
                score.reset_score()
            shape.reset_position()
            shape_speed *= 0.9

        if shape.ycor() < -300:
            shape.reset_position()
    except:
        game_on = False
