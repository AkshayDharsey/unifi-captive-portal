# Use a full Python image based on Debian (buster)
FROM python:3.12

# Install necessary system dependencies for mysqlclient
RUN apt-get update -y && \
    apt-get install -y --no-install-recommends \
    libmariadb-dev \
    gcc \
    python3-dev && \
    apt-get -y upgrade && \
    rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements.txt and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Set the Flask environment variable (Make sure Flask knows what app to run)
ENV FLASK_APP=app 

# Start the app (with 'flask run' and binding to all IPs)
CMD ["flask", "run", "--host=0.0.0.0", "--port=5000"]
