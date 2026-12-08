'''
This is supposed to show of how gravitational forces on some number of particles with a "random" mass and size.

What happens is that they stay really still at the start, then they accelerate really fast and can be described as exploding in a direction. 

Their movement was what brought me suprise, how they go from still to exploding speed really quickly.

When timestep is increesed the time for the them to start moving "fast" is decreesed while the time is incressed when decressing timestep.
'''

from view import *
from model import *
import math
import random # A library used to get "random" values in python, (nothing is truly random)

n = random.randint(2,10)
particles = []
radius = 0.5
for i in range(n):
    theta = i*2*math.pi/n
    u = Vec(random.uniform(-2,2),random.uniform(-2,2))
    mass = random.randint(2,10)
    radius = radius.__rmul__(mass/5)
    pos = 5 * u
    vel = Vec(0,0)
    particles.append(Particle(mass,pos,vel,radius))
    
try:
    simulation_loop(gravitational_force, 0.00005, particles)
except TclError: # We don't get a massive error message everytime we close the view window
    pass