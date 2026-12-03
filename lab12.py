import math

class UniversalGravity:
    G = 0.1

class Sun:
    def __init__(self, name, radius, mass, temp):
        self.name = name
        self.radius = radius
        self.mass = mass
        self.temp = temp
        self.x = 0.0
        self.y = 0.0

    def get_mass(self):
        return self.mass

    def get_x_pos(self):
        return self.x

    def get_y_pos(self):
        return self.y

    def __str__(self):
        return self.name

class Planet:
    def __init__(self, name, radius, mass, distance,
                 vel_x, vel_y, color):
        self.name = name
        self.radius = radius
        self.mass = mass
        self.distance = distance
        self.x = distance
        self.y= 0.0
        self.vel_x = vel_x
        self.vel_y = vel_y
        self.color = color

    def get_mass(self):
        return self.mass

    def get_distance(self):
        return self.distance

    def get_x_pos(self):
        return self.x

    def get_x_vel(self):
        return self.vel_x

    def get_y_pos(self):
        return self.y

    def get_y_vel(self):
        return self.vel_y

    def set_x_vel(self, new_x_vel):
        self.vel_x = new_x_vel

    def set_y_vel(self, new_y_vel):
        self.vel_y = new_y_vel

    def move_to(self, new_x, new_y):
        self.x = new_x
        self.y = new_y

    def __str__(self):
        return f"{self.name}: ({self.x}, {self.y})"

class SolarSystem:
    def __init__(self):
        self.the_sun = None
        self.planets = []

    def add_planet(self, planet):
        self.planets.append(planet)

    def add_sun(self, sun):
        self.the_sun = sun

    def show_planets(self):
        for planet in self.planets:
            print(planet)

    def move_planets(self):
        dt = .001
        U = UniversalGravity # Constant time interval for each solar system iteration.

        for planet in self.planets:
            # Move the distance covered in the interval dt
            planet.move_to(
                planet.get_x_pos() + dt * planet.get_x_vel(),
                planet.get_y_pos() + dt * planet.get_y_vel())

            # After move we need to calculate the new distance from the sun using the distance formula.
            dist_x = self.the_sun.get_x_pos() - planet.get_x_pos()
            dist_y = self.the_sun.get_y_pos() - planet.get_y_pos()
            new_distance = math.sqrt(dist_x**2 + dist_y**2)

            # Let's calculate our new acceleration so we can set our new velocity
            acc_x = U.G * self.the_sun.get_mass()*dist_x/new_distance**3
            acc_y = U.G * self.the_sun.get_mass()*dist_y/new_distance**3

            # Now let's calculate the new x and y velocities and update them for the planet
            planet.set_x_vel(planet.get_x_vel() + dt * acc_x)
            planet.set_y_vel(planet.get_y_vel() + dt * acc_y)

class Simulation:
    def __init__(self, solar_system, width, height, num_periods):
        self.solar_system = solar_system
        self.width = width
        self.height = height
        self.num_periods = num_periods

    def run(self):
        for period in range(self.num_periods):
            self.solar_system.move_planets()
            self.solar_system.show_planets()

if __name__ == '__main__':
    solar_system = SolarSystem()

    the_sun = Sun("SOL", 5000, 10000000, 5800)
    solar_system.add_sun(the_sun)

    earth = Planet("EARTH", 47.5, 1, 25, 5.0, 200.0, "green")
    solar_system.add_planet(earth)

    mars = Planet("MARS", 40.5, .1, 62, 10.0, 125.0, "red")
    solar_system.add_planet(mars)

    simulation = Simulation(solar_system, 500, 500, 2000)
    simulation.run()

