# WildID-AI

## AI-Powered Tiger Re-identification and Early-Warning System







WildID-AI is a hackathon prototype designed for a Tadoba wildlife-monitoring scenario.



The project aims to identify individual tigers from images, process wildlife video, record sightings, and display prototype alerts through a dashboard.



**Current mode: DEMO MODE**



This project is a prototype, not a validated wildlife-management or emergency-warning system.



## Project Goals



- Detect tigers in wildlife images and videos.

- Re-identify known tigers using individual stripe patterns.

- Record tiger sightings and associated metadata.

- Estimate proximity to village reference points.

- Display sightings and prototype alerts on a dashboard.

- Preserve unknown or uncertain results instead of inventing tiger identities.



## Technology Stack



- Python 3.10

- OpenCV for video processing

- SQLite for local data storage

- Streamlit for the dashboard

- Folium and Streamlit-Folium for mapping

- A pretrained detection or re-identification model, subject to team integration and testing



## Project Structure



```text

WildID-AI/
|-- app/
|   `-- dashboard.py
|-- data/
|   |-- crops/
|   |-- gallery/
|   |-- profiles/
|   `-- videos/
|-- database/
|-- logs/
|-- scripts/
|   |-- insert_fake.py
|   `-- video_test.py
|-- src/
|   `-- profile_db.py
|-- tests/
|-- config.py
|-- requirements.txt
|-- DASHBOARD_SKETCH.md
|-- README.md
`-- .gitignore