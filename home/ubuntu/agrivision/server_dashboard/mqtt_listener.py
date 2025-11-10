import json
from paho.mqtt import client as mqtt_client
from database import insert_data

# --- Configuration ---
BROKER = 'mqtt.eclipse.org'
PORT = 1883
TOPIC = "agrivision/data/+" # Subscribe to all devices
CLIENT_ID = 'server-listener'

def on_connect(client, userdata, flags, rc):
    """Callback function when the client connects to the broker."""
    if rc == 0:
        print("Server Listener Connected to MQTT Broker!")
        client.subscribe(TOPIC)
    else:
        print(f"Failed to connect, return code {rc}")

def on_message(client, userdata, msg):
    """Callback function when a message is received."""
    try:
        data = json.loads(msg.payload.decode())
        print(f"Received data from {data.get('device_id', 'Unknown')}: {data}")
        
        # Insert data into the SQLite database
        insert_data(data)
        
    except json.JSONDecodeError:
        print(f"Error decoding JSON payload: {msg.payload}")
    except Exception as e:
        print(f"An error occurred during message processing: {e}")

def run_listener():
    """Sets up and runs the MQTT listener client."""
    client = mqtt_client.Client(CLIENT_ID)
    client.on_connect = on_connect
    client.on_message = on_message
    
    try:
        client.connect(BROKER, PORT)
        client.loop_forever() # Blocks and listens for messages
    except KeyboardInterrupt:
        print("\nMQTT Listener stopped by user.")
    except Exception as e:
        print(f"Could not connect to MQTT broker: {e}")

if __name__ == '__main__':
    print("Starting AgriVision MQTT Listener...")
    run_listener()

# --- End of server_dashboard/mqtt_listener.py ---
