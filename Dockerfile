FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY position_coalescing.ipynb .
COPY run_solution.py .

ENTRYPOINT ["python", "run_solution.py"]
