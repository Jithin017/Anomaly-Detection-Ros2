# Anomaly Detection & Health Monitoring System (ROS 2)

This project implements a complete anomaly detection and predictive health monitoring pipeline using machine learning and ROS 2.

## Overview
The system detects abnormal behavior in multivariate sensor data, converts it into a continuous health index, and publishes real-time health and alert signals over ROS 2 topics.

## Architecture
1. **Anomaly Detection (ML)**
   - Isolation Forest–based anomaly scoring
   - Trained on early-cycle “healthy” data
2. **Health Index Estimation**
   - Normalized and smoothed degradation signal
3. **ROS 2 Integration**
   - Publishes `/engine/health_index`
   - Publishes `/engine/alert`

## Technologies Used
- Python
- Pandas, NumPy, Scikit-learn
- ROS 2 (rclpy)
- NASA CMAPSS Dataset

## ROS Topics
- `/engine/health_index` — Float32
- `/engine/alert` — Bool

## Use Case
Designed for predictive maintenance and adaptable to robotic systems such as hospital service robots and autonomous platforms.

## Author
Jithin Shaji
