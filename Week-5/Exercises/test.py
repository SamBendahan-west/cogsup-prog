from expyriment import design, control, stimuli
from expyriment.misc.constants import K_DOWN, K_UP, K_LEFT, K_RIGHT, K_SPACE, C_GREY, C_BLACK
import random

# exp = design.Experiment(name="Test")
# control.set_develop_mode()
# control.initialize(exp)

# # cue= stimuli.TextLine('FIND THE CIRCLE (LEFT/RIGHT)')
# # cue.present()



# ##RT
# # t0 = exp.clock.time 
# # key, rt = exp.keyboard.wait()  
# # feedback = stimuli.TextLine(f'IT TOOK YOU {rt:.0f} ms')
# # feedback.present()

# ##KEY pressed
# # key = exp.keyboard.wait()
# # feedback= stimuli.TextLine('YOU PRESSED' + key)
# # feedback.present()

# ##Find the circle

# screen_size = exp.screen.surface.get_size()
# center_x, center_y = screen_size[0] // 2, screen_size[1] // 2
# margin = 200


# circle = stimuli.Circle(radius=50, colour=(255, 0, 0)) 
# circle.position = (center_x + margin, center_y)


# square = stimuli.Shape()
# square.add_vertex((-50, -50))
# square.add_vertex((50, -50))
# square.add_vertex((50, 50))
# square.add_vertex((-50, 50))
# square.colour = (0, 0, 255)  
# square.position = (center_x - margin, center_y)



# cue= stimuli.TextLine('FIND THE CIRCLE (LEFT/RIGHT)')
# cue.present()
# exp.clock.wait(1000)

# exp.screen.clear()
# circle.plot(exp.screen)
# square.plot(exp.screen)
# exp.screen.update()
# t0 = exp.clock.time  

# key, rt = exp.keyboard.wait(keys=[K_LEFT, K_RIGHT])


# if key == K_RIGHT:
#     msg = "Correct"
# else:  
#     msg = "Incorrect"

# feedback = stimuli.TextLine(f"{msg}! RT = {rt:.0f} ms")
# feedback.present()
# exp.clock.wait(2000)

# control.end()



#### ADD to go quickly
control.set_develop_mode(True)

##test for subject number 
#control.start(subject_id=1)

exp= design.Experiment(name="circle Search")
exp.add_data_variable_names(["Trial_number" , "Blocks_name", "Condition (L/R)","Key_pressed", "RT", "Response"])

control.initialize(exp)

inst = stimuli.TextScreen(
    heading = "Instructions", 
    text= ("You will see a circle + a square. \n"
           "Press the LEFT or RIGHT arrow key to indicate where the circle is on the screen. \n\n"
           "Press SPACE to begin"), 
           text_size= 30, heading_size= 30
)

inst.preload()

l_side= (-200,0)
r_side= (200, 0)
circle = stimuli.Circle(radius=40, position=l_side, colour= C_GREY)
square = stimuli.Rectangle(size=(50,50), position=r_side, colour=C_GREY)
fixation = stimuli.FixCross()

circle.preload()
square.preload()
fixation.preload()

def r_trial(side):
    if side == "left":
        circle.position = l_side
        square.position= r_side
        correct_key = K_LEFT
    elif side == "right":
        circle.position = r_side
        square.position = l_side
        correct_key = K_RIGHT
    else:
        raise ValueError("Side must be LEFT or RIGHT")
    
    fixation.present()
    exp.clock.wait(500)
    square.present(clear = True, update = False)
    circle.present(clear=False, update= True)
    key, rt = exp.keyboard.wait ([K_LEFT, K_RIGHT])
    correct = (key == correct_key)

    feedback_text = "CORRECT" if correct else "INCORRECT"
    feedback_colour = (0, 180, 0) if correct else (220, 0, 0)
    feedback = stimuli.TextScreen(
        heading= f"{feedback_text}" ,
        text= f"RT: {rt} ms",
        text_size= 34,
        heading_size=34,
        heading_colour= feedback_colour,
        text_colour= feedback_colour
    )
    feedback.present()
    exp.clock.wait (1000)
    return key, rt, correct


## change subject id for each participants
control.start(subject_id=1)

inst.present()
exp.keyboard.wait(K_SPACE)

###for block trials (random/right only) (randomized between participants)
blocks = ["Block A", "Block B"] ###Block A(random), Block B(all the same side)
random.shuffle(blocks)

for block_trial in blocks:
    block_screen= stimuli.TextScreen(
        heading="New Block",
        text=f"{block_trial}\n\nPress SPACE to start the block.",
        text_size=30,
        heading_size=30)
    block_screen.present()
    exp.keyboard.wait(K_SPACE)


    for trial in range (10):
        if block_trial == "Block A":
            side = random.choice(["left", "right"])
        elif block_trial == "Block B":
            side = "right"
        key, rt, correct = r_trial(side)
        exp.data.add([trial+1, block_trial, side, key, rt, correct])

    ###only random trials
    # for trial in range (10):
    #     side = random.choice(["left", "right"])
    #     key, rt, correct = r_trial(side)
    #     exp.data.add([trial+1, side, key, rt, correct])

end_s =stimuli.TextScreen(
    heading = "Finished",
    text= "The experiment is now complete. Press SPACE to exit.",
    text_size=30,
    heading_size= 30,
)

end_s.present()
exp.keyboard.wait(K_SPACE)

control.end()