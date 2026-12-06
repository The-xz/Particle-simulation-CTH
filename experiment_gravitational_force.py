from view import *
from model import *
import math
import random # A library used to get "random" values in python, (nothing is truly random)

n = 3
particles = []
radius = 0.2
for i in range(n):
    theta = i*2*math.pi/n
    u = Vec(math.cos(theta),math.sin(theta))
    mass = random.randint(1,10)
    radius = radius.__rmul__(mass)
    pos = 5 * u
    vel = -1 * u 
    particles.append(Particle(mass,pos,vel,radius))
    
try:
    simulation_loop(gravitational_force, 0.00005, particles)
except TclError: # We don't get a massic error message everytime we close the view window
    pass