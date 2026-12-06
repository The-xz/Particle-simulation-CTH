from tkinter import *
from model import *
import time

root = Tk()

canvas = Canvas(root, bg="white", width=1000, height=700)
canvas.pack()

def to_canvas_coords(canvas, u):
    if type(u) == Vec:
        u = u.get_coords()
    
    u = (u[0], -u[1]) # I don't like that this is the inverted y axis =/
    v = canvas.winfo_reqwidth()/2 , canvas.winfo_reqheight()/2
    
    u_scaled = (Vec(u[0],u[1]).__rmul__(canvas.winfo_reqheight()/20)).get_coords() # 600/20 = 30
    
    u = v[0] + u_scaled[0], v[1] + u_scaled[1]
    return Vec(u[0], u[1])

def move_oval_to(canvas, o, u1, u2):
    u1 = to_canvas_coords(canvas, u1).get_coords()
    u2 = to_canvas_coords(canvas, u2).get_coords()
    canvas.coords(o, u1[0], u1[1], u2[0], u2[1])

def create_oval(canvas, particle):
    cords = particle.bounding_box()
    o = canvas.create_oval(0,0,0,0, fill="green")
    move_oval_to(canvas, o, cords[0], cords[1])
    return o

def simulation_loop(f, timestep, particles):
    dt = timestep
    dict = {}
    f(dt, particles, 75)
    
    for particle in particles:
        o = create_oval(canvas, particle)
        dict[particle] = o
                  
    while True:
        for o in dict:
            pos = dict[o]
            vectors = o.bounding_box()
            o.inertial_move(dt)
            move_oval_to(canvas, pos, vectors[0], vectors[1])
        #print(particles[0].position)
        canvas.update()