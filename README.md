# uba-ros2 — Rosbag + ROS 2 Package (leiva_pkg)

**Alumno:** Miguel Angel Leiva Martinez  
**Matrícula:** a2330  
**Curso:** Fundamentos de ROS2  
**Programa:** Especialización en Inteligencia Artificial — Universidad de Buenos Aires

---

## Rosbag seleccionado

Elegí el rosbag de TurtleBot3 del repositorio [irob-ist/turtlebot3_datasets](https://github.com/irob-ist/turtlebot3_datasets). Tiene datos de un TurtleBot3 haciendo SLAM en un ambiente cerrado, con tópicos como `/scan` (LiDAR), `/odom` (odometría) y `/tf` (transformaciones). Lo elegí porque me parece un buen ejemplo para visualizar cómo un robot explora un entorno de forma autónoma usando sensores reales, y además es liviano, así que no hay drama para correrlo en cualquier máquina.

## Descarga del Rosbag

```bash
# Opción 1: Descargar el rosbag de ejemplo de TurtleBot3
# Clonar el repositorio que contiene los datasets
git clone https://github.com/irob-ist/turtlebot3_datasets.git

# Copiar el bag al workspace
cp -r turtlebot3_datasets/bags/turtlebot3_slam_bag src/leiva_pkg/bags/
```



## Estructura del paquete

```
src/
└── leiva_pkg/
    ├── package.xml
    ├── CMakeLists.txt
    ├── launch/
    │   └── rosbag_viz.launch.py
    ├── config/
    │   ├── rviz_config.rviz
    │   └── rqt_perspective.perspective
    └── bags/
        └── (colocar aquí el rosbag descargado)
```

## Uso

```bash
# 1. Clonar este repositorio dentro de tu workspace ROS 2
cd ~/ros2_ws/src
git clone <URL_DE_ESTE_REPO> uba-ros2

# 2. Colocar el rosbag en la carpeta bags/
# (seguir instrucciones de descarga arriba)

# 3. Compilar
cd ~/ros2_ws
colcon build --packages-select leiva_pkg

# 4. Sourcear
source install/setup.bash

# 5. Ejecutar el launch (reproduce bag + RViz + RQT)
ros2 launch leiva_pkg rosbag_viz.launch.py bag_path:=<ruta_al_rosbag>
```

## Requisitos

- ROS 2 Humble (o superior)
- Paquetes: `rosbag2`, `rviz2`, `rqt`, `rqt_topic`, `rqt_graph`
- TurtleBot3 packages (para los mensajes)
