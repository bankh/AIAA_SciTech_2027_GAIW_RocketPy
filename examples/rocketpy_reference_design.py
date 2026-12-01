from rocketpy import Environment, Flight, Rocket, SolidMotor

env = Environment(latitude=30.648, longitude=-78.36, elevation=1400)
env.set_atmospheric_model(type="standard_atmosphere")

motor = SolidMotor(
    thrust_source=[[0.0, 0.0], [0.0762, 2772.95], [0.3046, 2640.9], [1.1423, 2508.86],
                   [1.9038, 2112.72], [2.3353, 1188.41], [2.5384, 0.0]],
    burn_time=2.538, dry_mass=1.2353, dry_inertia=(0.00357, 0.00357, 0.003474),
    nozzle_radius=0.0413, throat_radius=0.015, grain_number=2, grain_density=1750.0,
    grain_outer_radius=0.075, grain_initial_inner_radius=0.035,
    grain_initial_height=0.0641, grain_separation=0.004,
    grains_center_of_mass_position=0.1131, center_of_dry_mass_position=0.0931,
    nozzle_position=0, coordinate_system_orientation="nozzle_to_combustion_chamber")

rocket = Rocket(radius=0.1018, mass=35.142, inertia=(18.1856, 18.1856, 0.18191),
                power_off_drag=0.48, power_on_drag=0.545,
                center_of_mass_without_motor=0,
                coordinate_system_orientation="tail_to_nose")
rocket.add_motor(motor, position=-1.011)
rocket.add_nose(length=0.4286, kind="ogive", position=1.0317)
rocket.add_trapezoidal_fins(n=4, root_chord=0.2432, tip_chord=0.1612,
                            span=0.1558, position=-0.846)

flight = Flight(rocket=rocket, environment=env, rail_length=6.12,
                inclination=85.3, heading=0, terminate_on_apogee=True)

print(f"apogee above launch site  {flight.apogee - env.elevation:8.1f} m")
print(f"time to apogee            {flight.apogee_time:8.2f} s")
print(f"peak Mach number          {flight.max_mach_number:8.3f}")
print(f"rail-exit velocity        {flight.out_of_rail_velocity:8.2f} m/s")
print(f"static margin at ignition {rocket.static_margin(0):8.2f} cal")
print(f"dry mass                  {rocket.dry_mass:8.2f} kg")
