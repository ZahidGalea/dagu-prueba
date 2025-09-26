FROM python:3.13-slim
WORKDIR app

# Instalar dependencias Python (puedes agregar más según necesites)
COPY requirements.txt* ./
RUN pip install --no-cache-dir -r requirements.txt 2>/dev/null || echo "No requirements.txt found"

# Copiar código Python
COPY . .