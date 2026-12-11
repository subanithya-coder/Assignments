from timeit import main

import pyautogui
import time
import webbrowser
import pyscreeze
import pyperclip

def write_data(data):

    # Move to the next input field (adjust coordinates as needed)
    pyautogui.press('tab')  # Press Tab to move to the next input field
    time.sleep(1)  # Wait for a second before typing the next data

    # Type the data into the input field
    pyautogui.typewrite(data, interval=0.05)  # Adjust typing speed as needed
    time.sleep(1)  # Wait for a second before moving to the next field

    

def main():
    #Step 1: Open an existing text file which has got the Google Form link and the data to be filled in the form
    with open('Google_Form_Data.txt', 'r') as file:
        data = file.read()

        #check for empty file
        if not data.strip():
            print("The file is empty. Please provide data in the file.")
        else:
            lines = data.splitlines()  # Split the data into lines

    #Step 2: Iterate through each line and process the data accordingly
    for line in lines:
        if not line.strip():  # Skip empty lines
            continue  # Skip empty lines

    #Step 3: Check if line contains url so that we can open the form in the browser and fill the data
        elif line.startswith("http"):
            # Open the Google Form URL in the default web browser
            url = line.strip()
            webbrowser.open(url)
            time.sleep(5)  # Wait for the page to load
            
    #Step 4: Move the mouse to the first input field (adjust coordinates as needed) and start filling the form
            pyautogui.moveTo(946, 722)  # Adjust these coordinates based on your screen resolution
            pyautogui.click()  # Click to focus on the first input field  

            continue
        else:
            write_data(line.strip())

    #Step 5: Take a screenshot of the filled form
    screenshot = pyautogui.screenshot()
    screenshot.save('filled_form_screenshot.png')  # Save the screenshot to a file

    #Step 6: Submit the form (adjust coordinates as needed)
    pyautogui.press('tab')  # Move to the submit button (adjust as needed)
    time.sleep(1)  # Wait for a second before clicking the submit button
    
    pyautogui.hotkey('ctrl', 'c')  # Copy the data from clipboard (if needed)
    time.sleep(1)  # Wait for a second before clicking the submit button

    button_text = pyperclip.paste()  # Get the text from the clipboard  
    print(f"Button text: {button_text}")  # Print the button text for debugging purposes

    # if button_text.lower() == "submit":  # Check if the button text is "Submit"
    #    pyautogui.click()  # Click to submit the form   
    #    screenshot = pyautogui.screenshot()
    #    screenshot.save('submitted_form_screenshot.png')  # Save the screenshot of the submitted form

    
main()