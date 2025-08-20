# LTSpice Simulation Calculations
# Based on P. Gaynor Lecture Notes

# Parameters
V_source = 15            # Source voltage (V)
V_output = 7             # Output voltage (V)
delta_V_out = V_output * 0.01
delta_V_source = V_source * 0.01
f_switch = 80e3          # Switching frequency (Hz)
I_output = 2.5           # Output current (A)
duty_ratio = 0.5         # Duty ratio
chosen_inductance = 150e-6
max_flux_density = 0.3
core_area = 55.4e-6

# Calculations
def calculate_inductance(V_source, f_switch, I_output):
    return V_source / (8 * f_switch * I_output)

def calculate_output_capacitance(V_output, delta_V_out, duty_ratio, Inductance, f_switch):
    return (V_output / delta_V_out) * ((1 - duty_ratio) / (8 * Inductance * f_switch ** 2))

def calculate_change_in_inductor_current(V_source, V_output, duty_cycle, Inductance, f_switch):
    return (V_source - V_output) * duty_cycle / (Inductance * f_switch)



def calculate_input_capacitance(I_output, delta_V_source, f_switch):
    return I_output / (4 * delta_V_source * f_switch)

def calculate_number_of_windings(chosen_inductance, max_inductor_current, max_flux_density, inductance_area):
    return (chosen_inductance * max_inductor_current) / (max_flux_density * inductance_area)

# Results
Inductance = calculate_inductance(V_source, f_switch, I_output)
change_in_inductor_current = calculate_change_in_inductor_current(V_source, V_output, duty_ratio, chosen_inductance, f_switch)
output_capacitance = calculate_output_capacitance(V_output, delta_V_out, duty_ratio, chosen_inductance, f_switch)
input_capacitance = calculate_input_capacitance(I_output, delta_V_source, f_switch)
number_of_windings = calculate_number_of_windings(chosen_inductance, I_output, max_flux_density, core_area)

print(f"Minimum Inductance: {Inductance:.6e} H")
print(f"Output Capacitance: {output_capacitance:.6e} F")
print(f"Change in Inductor Current: {change_in_inductor_current:.6e} A")
print(f"Input Capacitance: {input_capacitance:.6e} F")
print(f"Number of Windings: {number_of_windings:.2f}")
