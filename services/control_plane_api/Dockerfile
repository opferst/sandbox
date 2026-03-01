FROM python:3.11-slim
WORKDIR /app
COPY core /app/core
COPY services/control_plane_api /app/services/control_plane_api
RUN pip install --no-cache-dir -e /app/core
CMD ["uvicorn", "services.control_plane_api.main:app", "--host", "0.0.0.0", "--port", "8000"]
