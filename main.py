## Описание

## Глобальные переменные

import cv2
import numpy as np
from logic.logic_maker import OliverGirard
import torch

# Проверка доступности и объявление логики
num_cameras = 2
cameras = []

## Загрузка камер
for i in range(num_cameras): 
    cap = cv2.VideoCapture(i)
    if not cap.isOpened():
        print("Ошибка: Камера не обнаружена или занята")
    else:
        print("Камера успешно подключена!")
        cameras.append(cv2.VideoCapture(i))

cam_av = len(cameras)

model = 'model' #torch.load('nn/model.pth')

# Объявление функции логики
logic = OliverGirard()


## Запуск основного цикла
while True:

    action = cv2.waitKey(1) & 0xFF
    cam_ret = []
    cam_frames = []
    
    # Вывод изображений пользователю
    for i, cam in enumerate(cameras):
        ret, frame = cam.read()
        if ret:
            cv2.imshow(f'Cam {i}', frame)
        

    # Вывод логики
    verdict = logic.pose_decide()

    # Завершение по кнопке
    if action == ord('q') or action == ord('й'):
        break

## Освобождение подключенных камер
for cam in range(cam_av):
    cameras[cam].release()

cv2.destroyAllWindows()