from expyriment import design, control, stimuli, misc


def draw_kanizsa_rect(aspect_ratio=1.0, rect_scale=0.25, circle_scale=0.05):
   
    screen_w, screen_h = exp.screen.size

    rect_width = int(screen_w * rect_scale)
    rect_height = int(rect_width / aspect_ratio)
    half_rect_w = rect_width / 2.0
    half_rect_h = rect_height / 2.0
    
    rect = stimuli.Rectangle(size=(rect_width, rect_height), 
                            colour=misc.constants.C_GREY,
                            position=(0, 0))
    
    
    circle_size = int(screen_w * circle_scale)
 
    
    
    pos_tl = (-half_rect_w,  half_rect_h)
    pos_tr = ( half_rect_w,  half_rect_h)
    pos_bl = (-half_rect_w , -half_rect_h)
    pos_br = ( half_rect_w, -half_rect_h)
    
    circle1 = stimuli.Circle(radius=(circle_size), colour="black", position=pos_tl)
    circle2 = stimuli.Circle(radius=(circle_size), colour="black", position=pos_tr)
    circle3 = stimuli.Circle(radius=(circle_size), colour="white", position=pos_bl)
    circle4 = stimuli.Circle(radius=(circle_size), colour="white", position=pos_br)
    

  

control.set_develop_mode(True)
exp = design.Experiment("Kanizsa-rec", background_colour=misc.constants.C_GREY)
control.initialize(exp)

bg_screen = stimuli.BlankScreen()
draw_kanizsa_rect(bg_screen, aspect_ratio=1, rect_scale=0.25, circle_scale=0.05)

control.start(subject_id=1)
bg_screen.present()
exp.keyboard.wait()
control.end()

