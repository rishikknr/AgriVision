import time
import json
import random
from paho.mqtt import client as mqtt_client

# --- Configuration ---
BROKER = 'mqtt.eclipse.org'  # Use a public broker for simulation
PORT = 1883
TOPIC = "agrivision/data/jetson_01"
CLIENT_ID = f'jetson-nano-client-{random.randint(0, 1000)}'

# --- Simulated Hardware Modules ---
from sensors.soil_sensor import SoilSensor
from sensors.ambient_sensor import AmbientSensor
from vision.cuda_inference import CudaInference

soil_sensor = SoilSensor()
ambient_sensor = AmbientSensor()
cuda_inference = CudaInference()

def connect_mqtt():
    """Connects to the MQTT broker."""
    def on_connect(client, userdata, flags, rc):
        if rc == 0:
            print("Connected to MQTT Broker!")
        else:
            print(f"Failed to connect, return code {rc}\n")

    client = mqtt_client.Client(CLIENT_ID)
    # client.username_pw_set(username, password) # Uncomment for secure connection
    client.on_connect = on_connect
    client.connect(BROKER, PORT)
    return client

def publish(client, data):
    """Publishes data to the MQTT topic."""
    msg = json.dumps(data)
    result = client.publish(TOPIC, msg)
    # result: [0, 1] - 0: success, 1: failure
    status = result[0]
    if status == 0:
        print(f"Sent `{msg}` to topic `{TOPIC}`")
    else:
        print(f"Failed to send message to topic {TOPIC}")

def run():
    """Main application loop."""
    client = connect_mqtt()
    client.loop_start()
    
    # Counter to simulate less frequent image analysis
    image_analysis_counter = 0
    IMAGE_ANALYSIS_INTERVAL = 6 # Analyze image every 6 sensor readings (e.g., every 30 minutes)

    while True:
        # 1. Read Environmental Sensors
        soil_data = soil_sensor.read_data()
        ambient_data = ambient_sensor.read_data()
        
        # 2. Prepare Base Data Payload
        payload = {
            "timestamp": time.time(),
            "device_id": CLIENT_ID,
            "soil_moisture": soil_data['moisture'],
            "soil_temp": soil_data['temperature'],
            "soil_ec": soil_data['ec'],
            "air_temp": ambient_data['temperature'],
            "air_humidity": ambient_data['humidity'],
            "crop_status": "N/A",
            "confidence": 0.0
        }

        # 3. Run CUDA-Accelerated Crop Health Analysis
        if image_analysis_counter % IMAGE_ANALYSIS_INTERVAL == 0:
            print("--- Running CUDA-Accelerated Image Analysis ---")
            # In a real scenario, a frame would be captured here
            # frame = camera.capture_frame() 
            
            # Simulate CUDA inference
            status, confidence = cuda_inference.run_inference()
            
            payload["crop_status"] = status
            payload["confidence"] = confidence
            print(f"Analysis Result: {status} (Confidence: {confidence:.2f})")
            
            image_analysis_counter = 0 # Reset counter

        # 4. Publish Data
        publish(client, payload)
        
        image_analysis_counter += 1
        time.sleep(5) # Wait for 5 seconds (Simulating a 5-minute interval)

if __name__ == '__main__':
    try:
        run()
    except KeyboardInterrupt:
        print("\nApplication stopped by user.")
        # In a real scenario, client.loop_stop() and cleanup would be called

# --- End of jetson_edge/main.py ---
