# AgriVision: IoT-based Smart Agriculture Monitoring System

## Overview

AgriVision is a proof-of-concept project for an IoT-based Smart Agriculture Monitoring System. It is designed to demonstrate the power of edge computing by utilizing the **NVIDIA Jetson Nano** for real-time data collection and accelerated crop health analysis using **CUDA** parallel processing.

The system monitors:
1.  **Environmental Data:** Soil moisture, temperature, and ambient air conditions.
2.  **Crop Health:** Real-time classification of crop health status (e.g., healthy, diseased) using a lightweight Deep Learning model optimized with **TensorRT**.

## Project Structure

The project is divided into two main components:

1.  **`jetson_edge`**: Code designed to run on the NVIDIA Jetson Nano. It handles sensor interfacing, image capture, CUDA-accelerated inference, and data publishing via MQTT.
2.  **`server_dashboard`**: Code for the central server/dashboard. It subscribes to the MQTT data stream, stores the data, and provides a web interface for visualization.

## Setup and Installation

### 1. Jetson Nano Setup (`jetson_edge`)

**Prerequisites:**
*   NVIDIA Jetson Nano Developer Kit (4GB recommended)
*   JetPack OS installed (includes CUDA, cuDNN, TensorRT)
*   Python 3.x

**Dependencies:**
The following Python libraries are required. Note that `tensorrt` and `opencv-python` must often be installed via the JetPack package manager or compiled from source on the Jetson Nano for full GPU support.

```bash
# On the Jetson Nano
cd jetson_edge
pip3 install -r requirements.txt
```

### 2. Server/Dashboard Setup (`server_dashboard`)

**Prerequisites:**
*   Python 3.x
*   An MQTT Broker (e.g., Mosquitto) running on the network.

**Dependencies:**

```bash
# On the Server (can be a separate machine or the Nano itself)
cd server_dashboard
pip3 install -r requirements.txt
```

### 3. Running the System

1.  **Start MQTT Broker:** Ensure your Mosquitto or other MQTT broker is running.
2.  **Start Dashboard Listener:**
    ```bash
    cd server_dashboard
    python3 mqtt_listener.py
    ```
3.  **Start Web Server:**
    ```bash
    cd server_dashboard
    python3 app.py
    ```
4.  **Start Edge Device:**
    ```bash
    cd jetson_edge
    python3 main.py
    ```

## Code Implementation Details

Due to the nature of the sandbox environment, the code provided simulates the hardware interactions (sensor reading, camera capture, CUDA inference) with placeholder functions. In a real-world deployment, these functions would be replaced with actual hardware interface code.

The `vision/cuda_inference.py` file demonstrates the structure for loading a TensorRT engine and running the inference, which is the key to leveraging the Jetson Nano's CUDA capabilities.
