# Task Manager

## Descripción
Task Manager es una aplicación de consola en Python que permite gestionar tareas personales con asistencia de IA. Combina la gestión tradicional de tareas (CRUD) con capacidades de IA para desglosar tareas complejas en subtareas manejables, utilizando la API de OpenAI.

## Características Principales
- ✅ Gestión completa de tareas (crear, leer, actualizar, eliminar)
- 🤖 Desglose automático de tareas complejas usando IA
- 💾 Persistencia de datos en JSON
- 🔒 Manejo seguro de credenciales mediante variables de entorno
- 🧪 Suite completa de tests unitarios

## Tecnologías Utilizadas
- Python 3.8+
- OpenAI API (GPT)
- python-dotenv (gestión de variables de entorno)
- unittest (testing)
- JSON (almacenamiento)

## Estructura del Proyecto
```
taskmanager/
│
├── main.py              # Punto de entrada y CLI
├── task_manager.py      # Lógica core del gestor
├── ai_services.py       # Integración con OpenAI
├── test_task_manager.py # Tests unitarios
├── tasks.json          # Almacenamiento de tareas
├── .env               # Variables de entorno
└── requirements.txt    # Dependencias
```

## Instalación y Configuración

### Requisitos Previos
- Python 3.8 o superior
- Cuenta en OpenAI con API key
- Git (opcional)

### Pasos de Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/NievesGC/taskmanager.git
cd taskmanager
```

2. Crear y activar entorno virtual:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Configurar API key de OpenAI:
   - Crear archivo `.env` en la raíz del proyecto
   - Agregar API key:
   ```env
   OPENAI_API_KEY=tu_api_key_aquí
   ```

## Uso de la API de OpenAI

### Configuración Inicial
```python
from ai_services import create_simple_task
from task_manager import TaskManager

tm = TaskManager()
```

### Ejemplo de Uso
```python
# Desglosar tarea compleja
subtareas = create_simple_task("Organizar conferencia virtual")

# Agregar subtareas generadas
for subtarea in subtareas:
    tm.add_task(subtarea)
```

## Pruebas
Ejecutar suite completa de tests:
```bash
python -m unittest discover
```

Tests específicos:
```bash
python -m unittest test_task_manager.py
```

## Persistencia de Datos
- Las tareas se almacenan en `tasks.json`
- Formato:
```json
[
  {
    "id": 1,
    "description": "Ejemplo de tarea",
    "completed": false
  }
]
```

## Funciones de IA
La integración con OpenAI permite:
- Desglose de tareas complejas en subtareas
- Sugerencias de organización
- Análisis de prioridades

### Ejemplo de Respuesta IA
```python
tarea = "Organizar conferencia virtual"
subtareas = create_simple_task(tarea)
# Retorna: ["Definir fecha y hora", "Preparar plataforma", ...]
```

## Seguridad
- Las credenciales de API se manejan via variables de entorno
- No se almacenan datos sensibles en el código
- Las tareas se guardan localmente
- Se implementa validación de entrada

## Limitaciones Conocidas
- Sin soporte para múltiples usuarios
- Almacenamiento local únicamente
- Sin interfaz gráfica
- Límites de la API de OpenAI (tokens/requests)

## Contribuciones
1. Fork del repositorio
2. Crear rama (`git checkout -b feature/AmazingFeature`)
3. Commit cambios (`git commit -m 'Add: característica'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir Pull Request

### Guías de Contribución
- Seguir PEP 8
- Añadir tests para nueva funcionalidad
- Documentar cambios en README
- Mantener compatibilidad hacia atrás

## Road Map
- [ ] Interfaz web
- [ ] Sincronización en la nube
- [ ] Soporte multi-usuario
- [ ] Categorías y etiquetas
- [ ] Notificaciones
- [ ] Integración con calendarios
- [ ] API REST
- [ ] Docker support

## Licencia
Este proyecto está bajo la Licencia MIT. Ver archivo `LICENSE` para más detalles.

## Autor
**Nieves Gómez Carrasco**
- GitHub: [@NievesGC](https://github.com/NievesGC)

---
Última actualización: Octubre 2025
