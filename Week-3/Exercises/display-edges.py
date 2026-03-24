from expyriment import design, control, stimuli
control.set_develop_mode()

exp = design.Experiment(name = "Edges")




# Initialize the experiment: Must be done before presenting any stimulus
control.initialize(exp)
screen_w, screen_h = exp.screen.size
square_size = int(screen_w * 0.05)
half = square_size / 2

pos_tl = (-screen_w/2 + half,  screen_h/2 - half)  # top-left
pos_tr = ( screen_w/2 - half,  screen_h/2 - half)  # top-right
pos_bl = (-screen_w/2 + half, -screen_h/2 + half)  # bottom-left
pos_br = ( screen_w/2 - half, -screen_h/2 + half)  # bottom-right



square1 = stimuli.Rectangle(size=(square_size, square_size), colour= ("red"), position=pos_tl, line_width=1)
square2 = stimuli.Rectangle(size=(square_size, square_size), colour= ("red"), position=pos_tr, line_width=1)
square3 = stimuli.Rectangle(size=(square_size, square_size), colour= ("red"), position=pos_bl, line_width=1)
square4 = stimuli.Rectangle(size=(square_size, square_size), colour= ("red"), position=pos_br, line_width=1)

bg_screen= stimuli.BlankScreen()
square1.plot(bg_screen)
square2.plot(bg_screen)
square3.plot(bg_screen)
square4.plot(bg_screen)

control.start(subject_id=1)
bg_screen.present()
exp.keyboard.wait()
control.end()