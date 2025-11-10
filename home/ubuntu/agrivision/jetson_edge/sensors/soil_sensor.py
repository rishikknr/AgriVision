import random
import time

class SoilSensor:
    """
    Simulated RS485/Modbus RTU Soil Sensor (Moisture, Temperature, EC).
    In a real implementation, this would use the 'pyserial' library to communicate
    with an RS485 adapter and send Modbus commands.
    """
    def __init__(self):
        print("SoilSensor: Initializing RS485 Modbus connection...")
        # self.serial_port = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)
        time.sleep(0.5)
        print("SoilSensor: Ready.")

    def read_data(self):
        """
        Simulates reading data from the sensor.
        Returns: Dictionary with moisture, temperature, and EC.
        """
        # Simulate reading Modbus registers
        moisture = round(random.uniform(20.0, 80.0), 1)  # %
        temperature = round(random.uniform(15.0, 35.0), 1) # Celsius
        ec = round(random.uniform(0.5, 3.0), 2) # mS/cm
        
        # print(f"SoilSensor: M={moisture}%, T={temperature}°C, EC={ec} mS/cm")
        
        return {
            "moisture": moisture,
            "temperature": temperature,
            "ec": ec
        }

# --- End of jetson_edge/sensors/soil_sensor.py ---
