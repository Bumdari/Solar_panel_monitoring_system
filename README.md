solar_ai/
├── ingest/
│ ├── __init__.py
│ └── base64_decoder.py
│
├── preprocess/
│ ├── __init__.py
│ ├── resize.py
│ ├── normalize.py
│ └── enhance.py
│
├── detect/
│ ├── __init__.py
│ ├── yolo_detector.py
│ └── inference.py
│
├── crop/
│ ├── __init__.py
│ └── panel_cropper.py
│
├── classify/
│ ├── __init__.py
│ ├── condition_classifier.py
│ └── inference.py
│
├── segment/
│ ├── __init__.py
│ ├── segmenter.py
│ └── inference.py
│
├── score/
│ ├── __init__.py
│ └── severity.py
│
├── decide/
│ ├── __init__.py
│ └── decision_engine.py
│
├── alert/
│ ├── __init__.py
│ ├── email.py
│ ├── telegram.py
│ └── webhook.py
│
├── api/
│ ├── __init__.py
│ └── main.py
│
├── db/
│ ├── __init__.py
│ ├── models.py
│ └── session.py
│
├── models/
│ ├── yolo/
└── run.py