import math

# Task (2/12): Define a class Vec

class Vec():
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __repr__(self):
        vector = str((self.x, self.y))
        return vector
    
    def __rmul__(self, factor):
        scaled_x = self.x * factor
        scaled_y = self.y * factor
        scaled_vector = Vec(scaled_x, scaled_y)
        return scaled_vector
    
    def __add__(self, other):
        vector = other.get_coords()
        added_vector_x = self.x + vector[0]
        added_vector_y = self.y + vector[1]
        added_vector = Vec(added_vector_x, added_vector_y)
        return added_vector
    
    def __sub__(self, other):
        vec = other.get_coords()
        subtracted_vector_x = self.x - vec[0]
        subtracted_vector_y = self.y - vec[1]
        subtracted_vector = Vec(subtracted_vector_x, subtracted_vector_y)
        return subtracted_vector
    
    def norm(self):
        euclidean_vector = math.sqrt(self.x ** 2 + self.y ** 2)
        return euclidean_vector
    
    def get_coords(self):
        return (self.x, self.y)
    
# Task (3/12): Additionally define a function dot(u, v)

def dot(u, v):
    u = u.get_coords()
    v = v.get_coords()
    dot_product = u[0] * v[0] + u[1] * v[1]
    return dot_product


# Task (4/12): Create a class Particle
class Particle():
    
    def __init__(self, mass, position, velocity, radius):
        self.mass = mass
        self.position = position
        self.velocity = velocity
        self.radius = radius
    
    # position = (t_1 - t_0)a + v_0
    def inertial_move(self, dt):
        self.position = dt * self.velocity + self.position
    
    def apply_force(self, dt, f):
        self.velocity = f.__rmul__(dt * (1 / self.mass)) + self.velocity
        return self.velocity
        
    def bounding_box(self):
        vec = self.position.get_coords()
        x = vec[0]
        y = vec[1]
        top_left = x - self.radius, y - self.radius
        bottom_right = x + self.radius, y + self.radius
        return Vec(top_left[0], top_left[1]), Vec(bottom_right[0], bottom_right[1])
    
def gravitational_force(dt, particles, G):
    for main_particle in particles:
        F_2 = Vec(0,0)
        for comparison_particle in particles:
            if main_particle != comparison_particle:
                r = main_particle.position.__sub__(comparison_particle.position).norm()
                F = (G * main_particle.mass * comparison_particle.mass)/(r**2)
                factor = F/r
                F_temp = main_particle.position.__sub__(comparison_particle.position).__rmul__(factor)
                print(f"r: {r}, F: {F}, F_temp: {F_temp}")
                F_2 = F_2.__add__(F_temp)
        print(f"F_2: {F_2}")
        print(f"1: {main_particle.velocity}")
        print(f"2: {main_particle.apply_force(dt, F_2)}")
        main_particle.velocity = main_particle.velocity.__add__(main_particle.apply_force(dt, F_2))        
        print(f"3: {main_particle.velocity}\n")