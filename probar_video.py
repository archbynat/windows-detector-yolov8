from ultralytics import YOLO

# Cargar tu modelo entrenado
model = YOLO("best.pt")

# Ejecutar la detección en el video
# (Show=True hace que se abra la ventana con las cajitas)
model.predict(source="Barcelona Walking Tour.mp4", show=True)
