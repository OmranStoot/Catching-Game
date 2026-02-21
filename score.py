from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.hideturtle()
        self.penup()
        self.goto(0,300)
        self.update_score()

    def update_score(self):
        self.clear()
        self.write(f"Score: {self.score}", align="center", font=("arial", 28, "normal"))
    
    def increase_score(self, points):
        self.score += points
        self.update_score()
    
    def reset_score(self):
        self.score = 0
        self.update_score()

    def gaame_over(self):
        self.goto(0,0)
        self.write("GAME OVER", align="center", font=("Courier", 28, "normal"))