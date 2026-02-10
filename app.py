import streamlit as st

import cv2

from detection import detect_and_count

from signal_logic import calculate_green_time

st.title(" AI Traffic signal control System")

video=cv2.VideoCapture("Data/Cars Moving On Road Stock Footage - Free Download.mp4")

frame_window=st.image([])

count_text=st.empty()

signal_text=st.empty()

while video.isOpened():

    ret,frame=video.read()

    if not ret:

        break

    frame, count=detect_and_count(frame)

    green_time=calculate_green_time(count)

    frame_window.image(frame,channels="BGR")

    count_text.write(f"vehicles Detected:{count}")

    signal_text.write(f"suggested Green signal Time:{green_time} sec")