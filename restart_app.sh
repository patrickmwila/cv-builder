#!/bin/bash
while true; do
    pkill -f "python app.py"
    source /home/patrickmwila/Projects/OperationWindsurf/cv-builder/venv/bin/activate
    python /home/patrickmwila/Projects/OperationWindsurf/cv-builder/app.py
    sleep 5
done
