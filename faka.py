import turtle
if __name__ == "__main__":
    def fourangle(a):
        for i in range(4):
            turtle.color("red")
            turtle.begin_fill()
            turtle.forward(a)
            turtle.left(90)
            turtle.end_fill()
        turtle.done()
    fourangle(200)
    print("I love Myself")