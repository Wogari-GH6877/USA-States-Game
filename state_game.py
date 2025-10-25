from turtle import Turtle,Screen
import pandas

turtle=Turtle()
s=Screen()
s.title("U-S-A State Game")
s.setup(width=800,height=700)


image="blank_states_img.gif"
s.addshape(image)

turtle.shape(image)

the_csv_data="50_states.csv"
state_data=pandas.read_csv(the_csv_data)
list_of_state=state_data.state.to_list()
num_answered=0
guessed_state=[]
while len(guessed_state) < 50:

    user_input=s.textinput(title=f"score: {num_answered}/50",prompt="Enter the State Names").title()

    if "Exit" == user_input:
        missing_state=[]
        for state in list_of_state:
            if state not in guessed_state:
                missing_state.append(state)
        new_data=pandas.DataFrame(missing_state)
        new_data.to_csv("states_to_learn.csv")
        break

    elif user_input in state_data.state.values :
        if user_input not in guessed_state:
            guessed_state.append(user_input)
            t=Turtle()
            t.penup()
            t.hideturtle()
            data=state_data[state_data.state==user_input]
            t.goto(int(data.x.iloc[0]),int(data.y.iloc[0]))
            t.write(user_input)
            num_answered+=1
    else:
        print("incorrect")








# s.exitonclick()