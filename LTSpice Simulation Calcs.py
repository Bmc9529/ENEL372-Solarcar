# LTSpice Simulation Calculationss

# Based on P. Gaynor Lecture Notes

# Defining variables
V_source = 15  # Source voltage in volts
V_output = 7  # Output voltage in volts
delta_V_out = V_output * 0.01 # Chosen Vout
f_switch = 50e3  # Switching frequency in hertz
I_output = 2.5  # Output current in amps
duty_ratio = 0.5  # Duty ratio (50%)

# Equation one - finding minimum inductance

# Inductance = V_source / (8 * Switching Frequency * Output Current)

def calculate_inductance(V_source, f_switch, I_output):
    return V_source / (8 * f_switch * I_output)

Inductance = calculate_inductance(V_source, f_switch, I_output)

print(f"Minimum Inductance > {Inductance} H")


# Equation two - finding capacitance

# Rearranged from: Change in Output voltage = Output voltage * ((1 - Duty Ratio) / (8 * Inductance * Capacitance * Switching Frequency))
# To: Output capacitance = ( Output voltage / Change in Output voltage) * ( (1 - Duty Ratio) / (8 * Inductance * Switching frequency))

def calculate_capacitance(V_output, delta_V_out, duty_ratio, Inductance, f_switch):
    return (V_output / delta_V_out) * ((1 - duty_ratio) / (8 * Inductance * f_switch ** 2))

Capacitance = calculate_capacitance(V_output, delta_V_out, duty_ratio, Inductance, f_switch)

print(f"Output Capacitance > {Capacitance} F")  
