# 🐳 IoT Docker Project – Sensor & Server with MQTT

## 📌 Project Overview

This project demonstrates a simple **IoT system** using **Docker containers**.
It simulates communication between devices using the **MQTT protocol**.

The system consists of:

* 🟢 **Sensor Container** → Generates and sends data
* 🟡 **MQTT Broker** → Handles message transfer
* 🔵 **Server Container** → Receives and displays data

---

## 🧠 Architecture

```
Sensor  →  MQTT Broker  →  Server
```

* The **Sensor** publishes temperature data.
* The **MQTT Broker** distributes messages.
* The **Server** subscribes and receives the data.

---

## 🛠️ Technologies Used

* 🐍 Python 3
* 🐳 Docker & Docker Compose
* 📡 MQTT (Eclipse Mosquitto)
* 📦 paho-mqtt library

---

## 📁 Project Structure

```
iot-docker-project/
│
├── sensor/
│   ├── sensor.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── server/
│   ├── server.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── docker-compose.yml
└── README.md
```

---

## ⚙️ How It Works

### 🟢 Sensor

* Generates random temperature values
* Publishes data to topic: `sensor/data`

### 🔵 Server

* Subscribes to topic: `sensor/data`
* Prints received messages

### 🟡 MQTT Broker

* Acts as a communication bridge between containers

---

## 🚀 Getting Started

### 1️⃣ Clone the project

```bash
git clone <your-repo-url>
cd iot-docker-project
```

---

### 2️⃣ Run the project

```bash
docker-compose up --build
```

---

### 3️⃣ Expected Output

#### 🟢 Sensor

```
Sensor started...
Sent: Temperature: 25
Sent: Temperature: 30
```

#### 🔵 Server

```
Server started...
Received: Temperature: 25
Received: Temperature: 30
```

---

## 🐳 Docker Concepts Used

| Concept        | Description                       |
| -------------- | --------------------------------- |
| Image          | Blueprint for containers          |
| Container      | Running instance of an image      |
| Dockerfile     | Instructions to build images      |
| docker-compose | Runs multiple containers together |

---

## 📡 Why MQTT?

MQTT is a lightweight protocol used in IoT because:

* Low bandwidth usage
* Fast communication
* Publish/Subscribe model

---

## 🔍 Key Learning Outcomes

* Understand containerization
* Build and run Docker containers
* Use docker-compose for multi-service apps
* Implement MQTT communication
* Simulate IoT systems without hardware

---

## 🎓 Conclusion

This project demonstrates how Docker can be used to simulate a real IoT system by:

* Isolating components into containers
* Enabling communication using MQTT
* Simplifying deployment and testing

---

## 🚀 Future Improvements

* 🌐 Add Web Dashboard
* 💾 Store data in database
* 📊 Real-time data visualization
* 📡 Connect to real sensors (Arduino / ESP32)

---

## 👨‍💻 Author

* Name: **[Abdelhakim Berrim]**
* Project: IoT Docker Simulation

---
