#importing turtle 
import turtle
screen=turtle.Screen()
screen.title('pookalam')

t=turtle.Turtle()
t.speed(0)
t.width(4)

#creating the outer circle
r=150
t.up()
t.goto(0,-300)
t.color('black')
t.begin_fill()
t.circle(300)
t.end_fill()
c=['dark red','dark orange','gold2','yellow','white']

#outer hexagon pattern
for i in range(4):
    for j in range(24):
        t.up()
        t.goto(0,0)
        t.down()
        t.color(c[i%4])
        t.begin_fill()
        t.circle(r,360,6)
        t.end_fill()
        t.rt(20)
    r-=10
    t.rt(50)
t.up()
t.setheading(0)
t.goto(0,-210)
t.down()
t.color('dark green')
t.begin_fill()
t.circle(210)
t.end_fill()

#petal colouring
for i in range(9):
    t.up()
    t.goto(0,0)
    t.down()
    t.pencolor('white')
    t.fillcolor('dark red')
    t.width(2)
    t.begin_fill()
    t.fd(120)
    t.rt(70)
    t.fd(90)
    t.rt(90)
    t.fd(80)
    t.end_fill()

r=120
colour=['red','orange','yellow','white']
for i in range(4):
    t.up()
    t.goto(0,-r)
    t.down()
    t.color(colour[i%4])
    t.begin_fill()
    t.circle(r)
    t.end_fill()
    r-=20
#petal outline
for i in range(9):
    t.up()
    t.goto(0,0)
    t.down()
    t.pencolor('white')
    t.width(2)
    t.fd(120)
    t.rt(70)
    t.fd(90)
    t.rt(90)
    t.fd(80)

#flower
for i in range(10):
    t.up()
    t.goto(0,0)
    t.down()
    t.color('red')
    t.begin_fill()
    t.fd(20)
    t.circle(8,200)
    t.fd(20)
    t.rt(180)
    t.rt(-17)
    t.end_fill()
t.hideturtle()
turtle.done()



    
            
