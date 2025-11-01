import pyautogui as gui
import keyboard
from PIL import Image, ImageGrab
import time
import math

# Function to get the pixel color at a specific location
def get_pixel(image, x, y):
    px = image.load()
    return px[x, y]

# Function to start the Dino game bot
def start():
    x, y, width, height = 0, 102, 1920, 872  # Dimensions for the screenshot area
    jumping_time = 0
    last_jumping_time = 0
    current_jumping_time = 0
    last_interval_time = 0

    # Coordinates and interval setup for obstacle detection
    y_search1, y_search2, x_start, x_end = 557, 486, 400, 415
    y_search_for_bird = 460

    time.sleep(3)  # Wait 3 seconds to switch to the Chrome Dino game window
    while True:
        # Press 'q' to quit the bot
        if keyboard.is_pressed('q'):
            break

        sct_img = gui.screenshot(region=(x, y, width, height))  # Take a screenshot
        bg_color = get_pixel(sct_img, 100, 100)  # Get the background color

        # Loop to check for obstacles
        for i in reversed(range(x_start, x_end)):
            # Check if there is an obstacle by comparing pixel color with background
            if get_pixel(sct_img, i, y_search1) != bg_color or get_pixel(sct_img, i, y_search2) != bg_color:
                keyboard.press('up')  # Jump
                jumping_time = time.time()
                current_jumping_time = jumping_time
                break
            if get_pixel(sct_img, i, y_search_for_bird) != bg_color:  # Check for bird obstacles
                keyboard.press("down")  # Duck
                time.sleep(0.4)
                keyboard.release("down")
                break

        # Calculate interval between jumps
        interval_time = current_jumping_time - last_jumping_time

        # Adjust speed if the game is accelerating
        if last_interval_time != 0 and math.floor(interval_time) != math.floor(last_interval_time):
            x_end += 4
            if x_end >= width:
                x_end = width

        last_jumping_time = jumping_time
        last_interval_time = interval_time

# Start the bot
start()
