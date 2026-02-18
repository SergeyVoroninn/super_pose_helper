## Описание

## Глобальные переменные

import cv2
import numpy as np
from logic.logic_maker import pose_decide
import torch

# Проверка доступности и объявление логики
num_cameras = 2
cameras = []

## Загрузка камер
for i in range(num_cameras): 
    cap = cv2.VideoCapture(i)
    if not cameras[i].isOpened():
        print("Ошибка: Камера не обнаружена или занята")
    else:
        print("Камера успешно подключена!")
        cameras.append(cv2.VideoCapture(i))

cam_av = len(cameras)

model = torch.load('nn/model.pth')

# Объявление функции логики
logic = pose_decide()


## Запуск основного цикла
while True:

    action = cv2.waitKey(1) & 0xFF
    cam_ret = []
    cam_frames = []
    
    # Вывод изображений пользователю
    for cam in range(cam_av):
        cam_ret[cam],cam_frames[cam] = cameras[cam].read()
        if cam_ret[cam]:
            cv2.imshow(f'Camera {cam}', cam_frames[cam])
    

    # Вывод логики
    




    # Завершение по кнопке
    if action == ord('q') or action == ord('й'):
        break

## Освобождение подключенных камер
for cam in range(cam_av):
    cameras[cam].release()

cv2.destroyAllWindows()