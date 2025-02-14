FROM python:3.9-slim
# Set working directory
WORKDIR /app
# Copy only requirements first (for caching layers)
COPY requirements.txt .
# Install dependencies with no cache to reduce image size
RUN pip install --no-cache-dir -r requirements.txt
# Copy the rest of the application
COPY . .
# Expose the application port
EXPOSE 10000
# Run the app using Gunicorn for production readiness
CMD ["gunicorn", "--bind", "0.0.0.0:10000", "app:app"]
