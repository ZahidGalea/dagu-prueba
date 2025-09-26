# Dagu Prueba - Docker ETL Setup

Este proyecto contiene una configuración de Docker Compose con dos contenedores:
1. **python-etl**: Contenedor Python con servidor SSH para ejecutar código ETL
2. **ssh-client**: Contenedor cliente para conectarse via SSH al contenedor Python

## Estructura del Proyecto

```
.
├── docker-compose.yml
├── etl/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── main.py
└── README.md
```

## Uso

### 1. Construir y levantar los contenedores

```bash
docker-compose up --build -d
```

### 2. Conectarse al contenedor SSH client

```bash
docker exec -it ssh-client bash
```

### 3. Conectarse via SSH al contenedor Python desde el cliente

Dentro del contenedor `ssh-client`:

```bash
# Conectarse con el usuario python-user
ssh python-user@python-etl

# Credenciales:
# Usuario: python-user
# Password: python123
```

### 4. Ejecutar código Python en el contenedor ETL

Una vez conectado via SSH al contenedor `python-etl`:

```bash
# Navegar al directorio ETL
cd /etl

# Ejecutar el script principal
python main.py

# Ejecutar cualquier otro script Python
python tu_script.py
```

## Características

- **Puerto SSH**: El contenedor Python expone SSH en el puerto 2222 del host
- **Volúmenes**: El directorio `./etl` está montado en `/etl` dentro del contenedor
- **Red aislada**: Los contenedores están en una red Docker privada
- **Persistencia**: Volumen `etl-data` para datos persistentes

## Conexión SSH directa desde el host

También puedes conectarte directamente desde tu máquina local:

```bash
ssh -p 2222 python-user@localhost
```

## Personalización

- Modifica `etl/requirements.txt` para agregar dependencias Python
- Agrega tus scripts Python en el directorio `etl/`
- El contenedor `ssh-client` puede ser reemplazado por cualquier otro servicio