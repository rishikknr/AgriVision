import random
import time

class AmbientSensor:
    """
    Simulated I2C Ambient Sensor (e.g., BME280 for Temp, Humidity).
    In a real implementation, this would use 'smbus2' or a dedicated library
    to communicate over the I2C bus.
    """
    def __init__(self):
        print("AmbientSensor: Initializing I2C connection...")
        # self.bus = smbus2.SMBus(1)
        # self.address = 0x76
        time.sleep(0.5)
        print("AmbientSensor: Ready.")

    def read_data(self):
        """
        Simulates reading data from the sensor.
        Returns: Dictionary with temperature and humidity.
        """
        # Simulate reading I2C registers
        temperature = round(random.uniform(20.0, 40.0), 1) # Celsius
        humidity = round(random.uniform(40.0, 90.0), 1) # %
        
        # print(f"AmbientSensor: T={temperature}°C, H={humidity}%")
        
        return {
            "temperature": temperature,
            "humidity": humidity
        }

# --- End of jetson_edge/sensors/ambient_sensor.py ---
