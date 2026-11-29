# Dashboard interactivo de rotación de empleados: análisis exploratorio del dataset IBM HR Analytics

El dataset IBM HR Analytics Employee Attrition & Performance, es un conjunto de datos público (disponible en Kaggle) creado por científicos de datos de IBM con fines analíticos y educativos. Contiene 1470 registros de empleados y 34 variables que describen aspectos demográficos, laborales, económicos y de percepción, junto con 1 variable objetivo *Attrition*, que indica si el empleado dejó la empresa, en este caso 237 de los 1470 empleados (16.1 %) se fueron. Se eligió este dataset porque permite aplicar distintas técnicas exploratorias y pruebas estadísticas a los datos numéricas y categóricos y porque plantea un problema de negocio concreto.

A partir de esto se realizó un análisis exploratorio EDA para identificar las características de los empleados asociadas con la rotación y las que podrían orientar acciones de retención, ya que la salida voluntaria de empleados de una organización, es un problema relevante para las áreas de Recursos Humanos porque implica costos de reclutamiento, capacitación y pérdida de conocimiento y entender qué características de los empleados se asocian con la decisión de irse les permite diseñar estrategias de retención más informadas. Los resultados se presentan en un dashboard interactivo con un lenguaje claro y sin tecnicismos, para que cualquier persona pueda consultar los hallazgos y para que sirva de ejemplo en casos reales.

## Link para ir al dashboard (Streamlit Community)
https://dashboard-rotacion-empleados-cvch4jpvgpnyx2zhvvlbnd.streamlit.app/ 

<img width="1907" height="999" alt="Screenshot 2026-11-28 194235" src="https://github.com/user-attachments/assets/44c68d2d-4aac-4fcc-8df9-38b16a311b95" />

<img width="1907" height="1015" alt="Screenshot 2026-11-28 194315" src="https://github.com/user-attachments/assets/c66b14c3-4a72-4451-893a-1900883b0268" />

<img width="1907" height="1008" alt="Screenshot 2026-11-28 194351" src="https://github.com/user-attachments/assets/3f70d4e9-2678-4945-9ac2-94dd72fc0083" />

## Hallazgos principales del EDA
- Los empleados que más se van de la empresa pertenecen a los cargos de representante de ventas (39.8%), técnico de laboratorio (23.9%) y recursos humanos (23.1%), que pertenecen a los niveles de trabajo 1, 2 y 3 es decir empleados con menos años de experiencia y que ganan menos dinero (en el nivel 3 los empleados en promedio ganan 10,000), mientras que los empleados que menos se van de la empresa son los directores de investigación (2,5%) y gerentes (4.9%) que pertenecen a los niveles de trabajo 4 y 5, es decir empleados con más años de experiencia y que ganan más dinero (en el nivel 5 los empleados en promedio ganan 19,000).

- Las horas extra (si o no) se relaciona moderadamente con la rotación, ya que hay una diferencia significativa de las horas extra entre los que se fueron y los que se quedaron que descarta que sea una casualidad, pero solo un poco más del 50% de los que hicieron horas extra se fueron de la empresa. Esta es una 
característica que no se asocia con el nivel de experiencia, ingresos o edad, por lo que no se ha podido determinar si se asocia con otras variables.

- Hay más cantidad de hombres que de mujeres en la empresa (60 % frente a 40 %), pero los sueldos y la rotación son similares en ambos géneros y en los dos grupos quienes se van tienen sueldos más bajos.

-  La satisfacción de los empleados con el ambiente laboral (escala del 1-4) es mayor en los empleados que se quedaron que en los que se fueron, aunque los que se fueron y los que se quedaron están repartidos en los 4 niveles, los que se quedaron tienen una mayor proporción en los niveles 3 y 4 (un poco más del 60% sumando los 2 niveles), mientras que los que se fueron tienen una mayor proporción en el nivel 1 (30%). 

## Instrucciones de instalación y ejecución local
### Requisitos previos
- Python 3.9 o superior ([descargar](https://www.python.org/downloads/)). Al instalarlo en Windows, marca la casilla **"Add Python to PATH"**.
- Opcional: Git. Si no lo tienes, puedes descargar el proyecto como ZIP.
### Pasos
**1. Obtener el proyecto**
- Opción A, con Git:
  ```bash
  git clone https://github.com/<tu-usuario>/<nombre-del-repositorio>.git
  cd <nombre-del-repositorio>
  ```
- Opción B, sin Git: en la página del repositorio pulsa **Code → Download ZIP**, descomprime la carpeta y abre una terminal dentro de ella.

**2. (Recomendado) Crear un entorno virtual**

```bash
python -m venv venv
venv\Scripts\activate
```
En macOS o Linux, el segundo comando es `source venv/bin/activate`.

**3. Instalar las librerías**
```bash
pip install -r requirements.txt
```

**4. Ejecutar el dashboard**
```bash
streamlit run app.py
```
**5. Abrir en el navegador**

Streamlit abre la página automáticamente. Si no lo hace, entra a: http://localhost:8501

Para cerrar el dashboard, vuelve a la terminal y pulsa `Ctrl + C`.

### Solución de problemas
- **`streamlit` no se reconoce como comando:** usa `python -m streamlit run app.py`.
- **No se encuentra el archivo del dataset:** ejecuta el comando desde la carpeta que contiene `app.py` y el archivo `Dataset.csv`.

## Creado por: 

**María Valentina Flórez Escalante**

**Curso: Programación para el análisis de datos**

**Universidad Nacional Abierta y a Distancia - UNAD**

**06 de diciembre de 2026**
