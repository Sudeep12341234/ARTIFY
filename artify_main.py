import cv2
import os
import tkinter as tk
from tkinter import filedialog, StringVar, messagebox
import threading
import numpy as np

# Create the root window
root = tk.Tk()
root.title("Cartoonify Image")
root.geometry("300x400")

# Fetch screen dimensions
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# StringVar for image path and cartoon style
image_path_var = StringVar()
cartoon_style_var = StringVar(root)
cartoon_style_var.set("1")

# Global variables to control video capture and saving
is_video_running = False
cartoon_image = None  # Global variable to store the cartoonified image
out = None  # Global VideoWriter object

def browse_image():
    image_path = filedialog.askopenfilename()
    image_path_var.set(image_path)
    image_path_entry.delete(0, tk.END)
    image_path_entry.insert(0, image_path)

def cartoonify_image(image):
    if cartoon_style_var.get() == "1":
        return cv2.stylization(image, sigma_s=150, sigma_r=0.25)
    elif cartoon_style_var.get() == "2":
        cartoon_image = cv2.stylization(image, sigma_s=80, sigma_r=0.4)
        bright_cartoon_image = cv2.convertScaleAbs(cartoon_image, alpha=1, beta=50)
        return bright_cartoon_image
    else:
        print("Invalid style selection.")
        return image

def cartoonize_frame(frame):
    color_frame = cv2.bilateralFilter(frame, d=9, sigmaColor=75, sigmaSpace=75)
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray_blur = cv2.medianBlur(gray_frame, 7)
    edges = cv2.adaptiveThreshold(gray_blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, blockSize=9, C=2)
    cartoon_frame = cv2.bitwise_and(color_frame, color_frame, mask=edges)
    return cartoon_frame

def display_image(image, window_name='Cartoon'):
    global cartoon_image
    cartoon_image = image
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.imshow(window_name, image)

def save_image():
    global cartoon_image
    if cartoon_image is None:
        messagebox.showerror("Error", "No cartoon image to save.")
        return

    save_path = filedialog.asksaveasfilename(defaultextension=".jpg", filetypes=[("Image Files", ".jpg .jpeg .png")])
    if save_path:
        cv2.imwrite(save_path, cartoon_image)
        messagebox.showinfo("Image Saved", "Image saved successfully!")

def preview_image():
    image_path = image_path_var.get()
    if not image_path:
        print("Error: No image selected. Please select an image.")
        return
    if not os.path.isfile(image_path):
        print("Error: Image file not found. Exiting.")
        return

    color_image = cv2.imread(image_path)
    preview_image_resized = cv2.resize(color_image, (200, 200))
    display_image(preview_image_resized, 'Preview')


import time  # For manual frame timing

def start_video_capture():
    global is_video_running, out
    is_video_running = True
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not cap.isOpened():
        print("Error: Could not open video capture.")
        return

    # Use a fixed FPS for the video writer
    fixed_fps = 20.0
    frame_duration = 1 / fixed_fps  # Time per frame in seconds

    # Define the codec and create VideoWriter object
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = cv2.VideoWriter('cartoonized_video.mp4', fourcc, fixed_fps, (screen_width, screen_height))

    if not out.isOpened():
        print("Error: Could not open video writer.")
        return

    last_time = time.time()

    while is_video_running:
        ret, frame = cap.read()
        if not ret:
            print("Failed to capture video")
            break

        # Resize frame to screen dimensions
        frame_resized = cv2.resize(frame, (screen_width, screen_height))

        # Apply cartoon effect
        cartoon_frame = cartoonize_frame(frame_resized)

        # Display the resulting frame
        cv2.imshow('Video Feed', cartoon_frame)

        # Write the resized frame to the output file
        out.write(cartoon_frame)

        # Wait to maintain fixed FPS
        elapsed_time = time.time() - last_time
        if elapsed_time < frame_duration:
            time.sleep(frame_duration - elapsed_time)
        last_time = time.time()

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    out.release()
    cv2.destroyAllWindows()



def stop_video_capture():
    global is_video_running
    is_video_running = False

def cartoonify_selected_image():
    image_path = image_path_var.get()
    if not image_path:
        print("Error: No image selected. Please select an image.")
        return
    if not os.path.isfile(image_path):
        print("Error: Image file not found. Exiting.")
        return

    color_image = cv2.imread(image_path)
    cartoon_image = cartoonify_image(color_image)
    display_image(cartoon_image)

# GUI Components
image_path_label = tk.Label(root, text="Image Path:")
image_path_label.pack()
image_path_entry = tk.Entry(root)
image_path_entry.pack()
image_path_button = tk.Button(root, text="Browse", command=browse_image)
image_path_button.pack()

cartoon_style_label = tk.Label(root, text="Cartoon Style:")
cartoon_style_label.pack()
cartoon_style_option = tk.OptionMenu(root, cartoon_style_var, "1", "2")
cartoon_style_option.pack()

cartoonify_button = tk.Button(root, text="Cartoonify", command=cartoonify_selected_image)
cartoonify_button.pack()

save_button = tk.Button(root, text="Save Image", command=save_image)
save_button.pack()

preview_button = tk.Button(root, text="Preview Original", command=preview_image)
preview_button.pack()

video_button = tk.Button(root, text="Start Video Capture", command=lambda: threading.Thread(target=start_video_capture).start())
video_button.pack()

stop_video_button = tk.Button(root, text="Stop Video Capture", command=stop_video_capture)
stop_video_button.pack()

root.mainloop()
