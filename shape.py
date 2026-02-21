from turtle import Turtle
import random
import time 

class Shape(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.y_move = -10
        self.shapes = ("square", "turtle", "circle", "triangle")
        self.colors = ("white", "orange", "red", "blue", "green", "yellow")
        self.reset_position()

    def reset_position(self):
        self.goto(random.randint(-250, 250), 300) 
        random_shape = random.choice(self.shapes)
        self.shape(random_shape)    

        if random_shape == "turtle" and random.randint(1,10) == 1:
            self.color("white")
        else:
            self.color(random.choice(self.colors))

        random_size = random.uniform(0.5, 2)
        self.shapesize(random_size, random_size)
        
    def drop(self):
        if self.ycor() >= -300:
            self.goto(self.xcor(), self.ycor() + self.y_move)
