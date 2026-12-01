# Dashboard interactivo de rotación de empleados: análisis exploratorio del dataset IBM HR Analytics

El dataset IBM HR Analytics Employee Attrition & Performance, es un conjunto de datos público (disponible en Kaggle) creado por científicos de datos de IBM con fines analíticos y educativos. Contiene 1470 registros de empleados y 34 variables que describen aspectos demográficos, laborales, económicos y de percepción, junto con 1 variable objetivo *Attrition*, que indica si el empleado dejó la empresa, en este caso 237 de los 1470 empleados (16.1 %) se fueron. Se eligió este dataset porque permite aplicar distintas técnicas exploratorias y pruebas estadísticas a los datos numéricas y categóricos y porque plantea un problema de negocio concreto.

A partir de esto se realizó un análisis exploratorio EDA para identificar las características de los empleados asociadas con la rotación y las que podrían orientar acciones de retención, ya que la salida voluntaria de empleados de una organización, es un problema relevante para las áreas de Recursos Humanos porque implica costos de reclutamiento, capacitación y pérdida de conocimiento y entender qué características de los empleados se asocian con la decisión de irse les permite diseñar estrategias de retención más informadas. Los resultados se presentan en un dashboard interactivo con un lenguaje claro y sin tecnicismos, para que cualquier persona pueda consultar los hallazgos y para que sirva de ejemplo en casos reales.

## Link para ir al dashboard (Streamlit Community)
https://dashboard-rotacion-empleados-cvch4jpvgpnyx2zhvvlbnd.streamlit.app/ 

<img width="1907" height="1009" alt="Screenshot 2026-11-30 182701" src="https://github.com/user-attachments/assets/43cbfde9-4e57-4a9d-9463-58e4529dc810" />
<img width="1907" height="1011" alt="Screenshot 2026-11-30 182736" src="https://github.com/user-attachments/assets/d7b12627-4783-4228-83e7-4fb8fe3629fd" />
<img width="1907" height="1007" alt="Screenshot 2026-11-30 182809" src="https://github.com/user-attachments/assets/f7ade4e9-6f17-4f33-a4d3-196bc4fa5a91" />

## Hallazgos principales del EDA
- **Los cargos de nivel bajo son los que más se van.** Representantes de ventas (39.8%), técnicos de laboratorio (23.9%) y recursos humanos (23.1%). Pertenecen a los niveles 1, 2 y 3: menos años de experiencia y menores ingresos (en el nivel 3 ganan en promedio 10,000).
- **Los cargos de nivel alto son los que menos se van.** Directores de investigación (2.5%) y gerentes (4.9%), de los niveles 4 y 5: más experiencia y mayores ingresos (en el nivel 5 ganan en promedio 19,000).
- **Las horas extra se relacionan moderadamente con la rotación.** La diferencia entre quienes se fueron y quienes se quedaron descarta que sea casualidad, pero solo un poco más del 50% de los que hicieron horas extra se fueron. No se asocia con experiencia, ingresos o edad, y no se pudo determinar si se asocia con otras variables.
- **El género no marca diferencia.** Hay más hombres que mujeres (60 % frente a 40 %), pero los sueldos y la rotación son similares en ambos géneros; en los dos grupos, quienes se van tienen sueldos más bajos.
- **Quienes se quedaron valoran mejor el ambiente laboral (escala 1-4).** Un poco más del 60% de ellos está en los niveles 3 y 4, mientras que quienes se fueron se concentran más en el nivel 1 (30%). Ambos grupos están repartidos en los 4 niveles.

## Instrucciones de instalación y ejecución local
### Requisitos previos
- Python 3.9 o superior ([descargar](https://www.python.org/downloads/)). Al instalarlo en Windows, marca la casilla **"Add Python to PATH"**.
- Opcional: Git. Si no lo tienes, puedes descargar el proyecto como ZIP.
### Pasos
**1. Obtener el proyecto**
- Opción A, con Git:
  ```bash
  git clone https://github.com/mariaflorez02/dashboard-rotacion-empleados.git
  cd dashboard-rotacion-empleados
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
