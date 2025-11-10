# AgriVision Project Research and System Overview

## 1. Project Goal
To develop an IoT-based Smart Agriculture Monitoring System, "AgriVision," that collects and analyzes environmental data (soil moisture, temperature, humidity) and crop health using an NVIDIA Jetson Nano, leveraging its CUDA-enabled GPU for high-speed parallel processing.

## 2. Core Components and Technologies

| Component | Technology/Model | Rationale |
| :--- | :--- | :--- |
| **Edge Computing Platform** | **NVIDIA Jetson Nano** | Provides a powerful, low-power platform for running Deep Learning models at the edge, essential for real-time crop health analysis. |
| **Parallel Processing** | **NVIDIA CUDA** | Used to accelerate the inference of the Deep Learning model for crop health, ensuring real-time performance and high Frame Per Second (FPS) processing. |
| **Environmental Sensors** | **RS485/Modbus RTU 3-in-1 Soil Sensor** (Moisture, Temp, EC) & **DHT22/BME280** (Air Temp, Humidity) | Provides robust, industrial-grade data collection for soil and ambient conditions. RS485 is preferred for long-distance, reliable communication in a field setting. |
| **Crop Health Monitoring** | **CSI Camera Module (e.g., Arducam IMX708)** & **Lightweight Deep Learning Model (e.g., MobileNetV3 or YOLO-Nano)** | High-resolution camera for capturing crop images. A lightweight DL model is chosen for efficient deployment and fast inference on the Jetson Nano's GPU. |
| **Data Communication** | **MQTT/LoRaWAN** | MQTT for local network communication (e.g., to a local server/dashboard). LoRaWAN is an option for long-range field deployment. We will focus on **MQTT** for the core system design. |
| **Data Storage & Visualization** | **Local SQLite DB** (on Nano) & **Web Dashboard (Flask/Streamlit)** | A simple, lightweight web interface to display real-time sensor data, crop health status, and historical trends. |

## 3. Proposed System Architecture

The AgriVision system will follow a three-tier architecture:

1.  **Sensing Layer (Field):**
    *   **Sensors:** Soil (Moisture, Temp, EC) and Ambient (Air Temp, Humidity).
    *   **Actuators (Future Scope):** Relays for irrigation pumps or ventilation.

2.  **Edge Processing Layer (Jetson Nano):**
    *   **Data Acquisition:** Reads data from sensors (via GPIO, I2C, or RS485 adapter).
    *   **Image Capture:** Captures high-resolution images of crops via the CSI camera.
    *   **Data Processing:**
        *   **Environmental Data:** Simple logging and threshold checking.
        *   **Crop Health Analysis:** Runs the lightweight DL model (e.g., MobileNetV3) on the captured image, accelerated by **CUDA**.
    *   **Communication:** Publishes processed data (sensor readings, crop health status, confidence score) to a central broker using **MQTT**.

3.  **Cloud/Local Server Layer (Dashboard):**
    *   **Data Ingestion:** MQTT Broker receives data from the Jetson Nano.
    *   **Data Storage:** Stores data in a time-series database (e.g., InfluxDB or simple SQLite/PostgreSQL for this project).
    *   **Visualization:** A web application (e.g., Flask/Streamlit) displays the real-time dashboard, historical graphs, and alerts.

## 4. CUDA Parallel Processing Focus (Crop Health)

The primary use of CUDA will be to accelerate the **inference phase** of the crop health Deep Learning model.

*   **Model:** A pre-trained, lightweight model (e.g., a MobileNetV3 variant) for plant disease classification.
*   **Acceleration:** The model will be converted to an optimized format (e.g., **TensorRT**) which is specifically designed to leverage the Jetson Nano's GPU and CUDA cores for maximum throughput (high FPS).
*   **Process:**
    1.  Camera captures frame.
    2.  Frame is pre-processed (resize, normalize).
    3.  TensorRT-optimized model runs inference on the GPU (CUDA).
    4.  Result (e.g., "Healthy," "Early Blight," "Late Blight") is returned in milliseconds.
    5.  Result is published via MQTT.

This design ensures that the Jetson Nano can handle the computationally intensive image analysis in real-time, which is the core value proposition of using the Jetson Nano and CUDA.
