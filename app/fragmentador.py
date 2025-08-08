import cv2
import os

def fragmentar_video(ruta_video, carpeta_salida, num_fragmentos=10):
    if not os.path.exists(carpeta_salida):
        os.makedirs(carpeta_salida)

    video = cv2.VideoCapture(ruta_video)
    total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))
    frames_por_fragmento = total_frames // num_fragmentos

    fragmentos_creados = []

    for i in range(num_fragmentos):
        video.set(cv2.CAP_PROP_POS_FRAMES, i * frames_por_fragmento)
        nombre_fragmento = f'fragmento_{i}.avi'
        out = cv2.VideoWriter(
            os.path.join(carpeta_salida, nombre_fragmento),
            cv2.VideoWriter_fourcc(*'XVID'),
            video.get(cv2.CAP_PROP_FPS),
            (int(video.get(cv2.CAP_PROP_FRAME_WIDTH)), int(video.get(cv2.CAP_PROP_FRAME_HEIGHT)))
        )
        for _ in range(frames_por_fragmento):
            ret, frame = video.read()
            if not ret:
                break
            out.write(frame)
        out.release()
        fragmentos_creados.append(nombre_fragmento)

    video.release()
    return fragmentos_creados
