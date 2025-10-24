from turtle import Turtle,Screen
import pandas

turtle=Turtle()
s=Screen()
s.title("U-S-A State Game")
s.setup(width=800,height=700)
# s.addshape(image)


image="blank_states_img.gif"
s.addshape(image)

turtle.shape(image)


user_input=s.textinput(title="Enter the State name",prompt="Enter the State Names").title()

the_csv_data="50_states.csv"
state_data=pandas.read_csv(the_csv_data)

if user_input in state_data.state.values :
    t=Turtle()
    t.penup()
    t.hideturtle()
    data=state_data[state_data.state==user_input]
    t.goto(int(data.x.iloc[0]),int(data.y.iloc[0]))
    t.write(user_input)
    print(user_input)
else:
    print("incorrect")


def get_mouse_click_cor(x,y):
    print(x,y)

s.onscreenclick(get_mouse_click_cor)
s.mainloop()




s.exitonclick()