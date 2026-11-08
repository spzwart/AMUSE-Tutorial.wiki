import numpy as np
from amuse.lab import *
from amuse.ext.orbital_elements import new_binary_from_orbital_elements
from amuse.ext.orbital_elements import get_orbital_elements_from_binary
from amuse.community.ph4.interface import Ph4
from matplotlib import pyplot as plt
from amuse.plot import scatter
from amuse.ext.orbital_elements import semimajor_axis_to_orbital_period

def initial_conditions():

    msun = 1 |units.MSun
    msaturn = 0.00028 |units.MSun
    a_saturn = 9.5 | units.au
    e_saturn = 0.05

    bodies = new_binary_from_orbital_elements(msun, msaturn, a_saturn, e_saturn) 
    bodies.name = ["sun", "saturn"]

    mjapetus = 1.8e+21 | units.kg
    a_japetus = 3.5617e+6 | units.km
    e_japetus = 0.028
    jbinary = new_binary_from_orbital_elements(msaturn, mjapetus, a_japetus, e_japetus)
    jbinary.name = ["fake_saturn_do_not_use_ever", "japetus"]
    japetus = jbinary[jbinary.name=="japetus"]
    jbinary.position -= jbinary[0].position
    jbinary.velocity -= jbinary[0].velocity

    saturn = bodies[bodies.name=="saturn"]
    japetus.position += saturn.position
    japetus.velocity += saturn.velocity
    bodies.add_particles(japetus)
    return bodies

if __name__ in ('__main__'):

    bodies = initial_conditions()
    a = [] | units.au
    e = []
    orbit = get_orbital_elements_from_binary(bodies[0:2], G=constants.G)
    print(f"Saturns orbit: {orbit}")
    a.append(orbit[2])
    e.append(orbit[3])
    orbit = get_orbital_elements_from_binary(bodies[1:3], G=constants.G)
    print(f"Japetuss orbit: {orbit}")
    a.append(orbit[2])
    e.append(orbit[3])

    scatter(bodies.x, bodies.y, s=2+300*np.sqrt(bodies.mass/bodies.mass.sum()), c='b', marker="*")
    #plt.show()

    #scatter(a, e)
    #plt.show()
    
    converter = nbody_system.nbody_to_si(bodies.mass.sum(), 1 | units.au)
    gravity = Ph4(converter)
    gravity.parameters.timestep_parameter = 0.01
    gravity.particles.add_particles(bodies)
    print(f"gravity.particles={gravity.particles}")
    print(f"bodies={bodies}")
    channel_from_gravity = gravity.particles.new_channel_to(bodies)
    channel_from_gravity.copy()
    print(f"bodies={bodies}")

    Porb = semimajor_axis_to_orbital_period(a[0], bodies[0:2].mass.sum())
    print(f"Orbit Jupiter= {Porb}")

    Ek0 = bodies.kinetic_energy()
    Ep0 = bodies.potential_energy()
    Etot0 = Ek0 + Ep0
    
    time = 0 | units.yr
    dt = Porb/100
    index = 0
    while gravity.model_time<Porb:
        time += dt
        gravity.evolve_model(time)
        channel_from_gravity.copy()
        Ek = bodies.kinetic_energy()
        Ep = bodies.potential_energy()
        Etot = Ek + Ep
        print(f"time={time.in_(units.yr)}, dE = {(Etot-Etot0)/Etot0}")
        bodies.position-=bodies[2].position
        plt.xlim(-10, 10)
        plt.ylim(-10, 10)
        scatter(bodies.x, bodies.y, s=2+300*np.sqrt(bodies.mass/bodies.mass.sum()))
        index += 1        
        filename = f"snapshot_i{index:04}.jpg"
        plt.savefig( filename)
        plt.close()
    gravity.stop()

