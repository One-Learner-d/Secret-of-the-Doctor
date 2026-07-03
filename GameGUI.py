import tkinter as tk
from tkinter import simpledialog, messagebox, PhotoImage,Toplevel
from PIL import Image, ImageTk
import datetime

# Includes all content in each scene
class SceneApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Doctor's Secret")
        self.root.geometry("800x700")
        self.root.resizable(False, False)
        self.current_scene = "front_door"
        self.images = {
            "front_door": PhotoImage(file="正门.png"),
            "yard": PhotoImage(file="院子.png"),
            "corridor1": PhotoImage(file="走廊1.png"),
            "corridor2": PhotoImage(file="走廊2.png"),
            "inside_door": PhotoImage(file="侧门走廊.png"),
            "staircase": PhotoImage(file="楼梯口.png"),
            "yellow_room": PhotoImage(file="黄屋.png"),
            "blue_room":PhotoImage(file="蓝屋.png"),
            "grey_room":PhotoImage(file="灰屋.png"),
            "black_room":PhotoImage(file="黑屋.png"),
            "light_green_room": PhotoImage(file="浅绿屋.png"),
            "corridor3": PhotoImage(file="走廊3.png"),
            "corridor4": PhotoImage(file="走廊4.png"),
            "purple_room": PhotoImage(file="紫屋.png"),
            "brown_room": PhotoImage(file="褐屋.png"),
            "deep_green_room": PhotoImage(file="深绿屋.png"),
            "orange_room": PhotoImage(file="橙屋.png"),
            "balcony": PhotoImage(file="阳台.png"),
            "inventory": self.resize_image("背包.png", (100, 100)),
            "deep_green_key": self.resize_image("深绿钥匙.png", (10, 10)),
            "purple_key": self.resize_image("紫钥匙.png", (10, 10)),
            "brown_key": self.resize_image("褐钥匙.png", (10, 10)),
            "orange_key": self.resize_image("橙钥匙.png", (10, 10)),
            "drawer_key": self.resize_image("抽屉钥匙.png", (10, 10)),
            "stick": self.resize_image("长木棍.png", (30, 30)),
            "paper_airplane": self.resize_image("纸飞机.png", (30, 30)),
            "phone_line": self.resize_image("电话线.png", (20, 20)),
            "box": self.resize_image("盒子.png", (30, 30)),
        }
        self.label = tk.Label(root, image=self.images[self.current_scene])
        self.label.pack(expand=True)
        self.init_buttons()
        self.inventory = [] #Add bag attributes
        self.picked_items = {} #Track picked up items

        #Add start_game_button
        self.start_game_button = tk.Button(self.root, text="Start Game", width=15, command=self.start_game)
        self.start_game_button.place(x=340, y=570)

    def start_game(self):
        messagebox.showinfo(" ", "Hello, detective! Your mission is to find out the truth about the attack on Doctor A.")
        self.change_scene("front_door")
        self.start_game_button.place_forget() #Hide the start_game_button

    # Create all buttons of the scenes
    def init_buttons(self):
        self.buttons = {}
        self.buttons["view_inventory"] = tk.Button(self.root, image=self.images["inventory"], width=100, height=100, command=self.view_inventory)
        self.buttons["view_inventory"].place(x=15, y=580)

        self.buttons["front_door_right"] = tk.Button(self.root, text="right", width=6, command=lambda:self.change_scene("yard"))
        self.buttons["front_door_password"] = tk.Button(self.root, text="Lock", width=12, command=self.enter_password, bg='#999966')

        self.buttons["yard_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("front_door"))
        self.buttons["stick"] = tk.Button(self.root, image=self.images["stick"], width=30,command=lambda:self.pick_item("stick"))
        self.buttons["paper_airplane"] = tk.Button(self.root, image=self.images["paper_airplane"], width=30, command=self.pick_paper_airplane)

        self.buttons["corridor1_left"] = tk.Button(self.root, text="left", width=6, command=lambda:self.change_scene("yellow_room"))
        self.buttons["corridor1_forward"] = tk.Button(self.root, text="forward", width=6, command=lambda:self.enter_door("blue"))
        self.buttons["corridor1_right"] = tk.Button(self.root, text="right", width=6, command=lambda:self.change_scene("corridor2"))
        self.buttons["corridor1_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("inside_door"))

        self.buttons["yellow_room_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("corridor1"))
        self.buttons["deep_green_key"] = tk.Button(self.root, image=self.images["deep_green_key"], width=10, command=lambda:self.pick_item("deep_green_key"))

        self.buttons["blue_room_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("corridor1"))
        self.buttons["screen"] = tk.Button(self.root, bg = "#ccffff", width= 3, command =self.truth)

        self.buttons["inside_door_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("corridor1"))
        self.buttons["inside_door_forward"] = tk.Button(self.root, text="forward", width=6, command=lambda:self.change_scene("black_room"))
        self.buttons["inside_door_right"] = tk.Button(self.root, text="right", width=6, command=lambda:self.change_scene("front_door"))

        self.buttons["black_room_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("inside_door"))
        self.buttons["purple_key"] = tk.Button(self.root, image=self.images["purple_key"], width=10,command=lambda:self.pick_item("purple_key"))

        self.buttons["corridor2_left"] = tk.Button(self.root, text="left", width=6, command=lambda:self.change_scene("corridor1"))
        self.buttons["corridor2_forward"] = tk.Button(self.root, text="forward", width=6, command=lambda:self.change_scene("grey_room"))
        self.buttons["corridor2_right"] = tk.Button(self.root, text="right", width=6, command=lambda:self.change_scene("staircase"))

        self.buttons["grey_room_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("corridor2"))
        self.buttons["phone_wrong"] = tk.Button(self.root,text=" ",bg='#003333', width=3, command=self.phone_wrong)

        self.buttons["staircase_forward"] = tk.Button(self.root, text="forward", width=6, command=lambda:self.change_scene("light_green_room"))
        self.buttons["staircase_left"] = tk.Button(self.root, text="left", width=6, command=lambda:self.change_scene("corridor3"))
        self.buttons["staircase_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("corridor2"))

        self.buttons["light_green_room_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("staircase"))
        self.buttons["brown_key"] = tk.Button(self.root, image=self.images["brown_key"], width=10, command=lambda:self.pick_item("brown_key"))

        self.buttons["corridor3_left"] = tk.Button(self.root, text="left", width=6, command=lambda:self.change_scene("corridor4"))
        self.buttons["corridor3_forward"] = tk.Button(self.root, text="forward", width=6, command=lambda:self.enter_door("purple"))
        self.buttons["corridor3_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("staircase"))
        self.buttons["corridor3_right"] = tk.Button(self.root, text="right", width=6, command=lambda:self.enter_door("brown"))

        self.buttons["brown_room_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("corridor3"))
        self.buttons["phone_line"] = tk.Button(self.root, image=self.images["phone_line"], width=20, command=lambda: self.pick_item("phone_line"))

        self.buttons["purple_room_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("corridor3"))
        self.buttons["drawer"] = tk.Button(self.root, text="lock", bg="#EECFA1", width=3, command=self.drawer)

        self.buttons["corridor4_left"] = tk.Button(self.root, text="left", width=6, command=lambda:self.change_scene("balcony"))
        self.buttons["corridor4_forward"] = tk.Button(self.root, text="forward", width=6, command=lambda:self.enter_door("orange"))
        self.buttons["corridor4_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("corridor3"))
        self.buttons["corridor4_right"] = tk.Button(self.root, text="right", width=6, command=lambda:self.enter_door("deep green"))

        self.buttons["orange_room_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("corridor4"))
        self.buttons["drawer_key"] = tk.Button(self.root, image=self.images["drawer_key"], width=10, command=lambda:self.pick_item("drawer_key"))

        self.buttons["deep_green_room_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("corridor4"))
        self.buttons["box"] = tk.Button(self.root, image=self.images["box"], width=30, command=lambda:self.pick_item("box"))

        self.buttons["balcony_back"] = tk.Button(self.root, text="back", width=6, command=lambda:self.change_scene("corridor4"))
        self.buttons["orange_key"] = tk.Button(self.root, image=self.images["orange_key"], width=10, command=lambda:self.pick_item("orange_key"))

    # Set the appearance of each scene, including images and buttons in each scene
    def change_scene(self, scene):
        self.label.config(image=self.images[scene])
        self.current_scene = scene
        self.hide_buttons() #Hide all buttons first
        self.log_user_action(f"Changed scene to {scene}.") #Record when changing the scene

        if scene == "front_door":
            self.buttons["front_door_right"].place(x=690, y=587)
            self.buttons["front_door_password"].place(x=350, y=400)

        elif scene == "yard":
            self.buttons["yard_back"].place(x=380, y=650)
            if not self.picked_items.get("stick", False): #If the item has not been taken away
                self.buttons["stick"].place(x=600, y=550)
            if not self.picked_items.get("paper_airplane", False):
                self.buttons["paper_airplane"].place(x=460, y=150)

        elif scene == "corridor1":
            self.buttons["corridor1_left"].place(x=325, y=620)
            self.buttons["corridor1_forward"].place(x=375, y=590)
            self.buttons["corridor1_right"].place(x=425, y=620)
            self.buttons["corridor1_back"].place(x=375, y=650)

        elif scene == "inside_door":
            self.buttons["inside_door_back"].place(x=375, y=650)
            self.buttons["inside_door_forward"].place(x=375, y=590)
            self.buttons["inside_door_right"].place(x=425, y=620)

        elif scene == "black_room":
            self.buttons["black_room_back"].place(x=375, y=650)
            if not self.picked_items.get("purple_key", False):
                self.buttons["purple_key"].place(x=340, y=550)

        elif scene == "yellow_room":
            self.buttons["yellow_room_back"].place(x=375, y=650)
            if not self.picked_items.get("deep_green_key", False):
                self.buttons["deep_green_key"].place(x=650, y=425)

        elif scene == "blue_room":
            self.buttons["blue_room_back"].place(x=375, y=650)
            self.buttons["screen"].place(x=537, y=248)

        elif scene == "corridor2":
            self.buttons["corridor2_left"].place(x=325, y=610)
            self.buttons["corridor2_forward"].place(x=375, y=580)
            self.buttons["corridor2_right"].place(x=425, y=610)

        elif scene == "grey_room":
            self.buttons["grey_room_back"].place(x=350, y=620)
            self.buttons["phone_wrong"].place(x=365, y=463)

        elif scene == "staircase":
            self.buttons["staircase_left"].place(x=325, y=620)
            self.buttons["staircase_forward"].place(x=375, y=590)
            self.buttons["staircase_back"].place(x=375, y=650)

        elif scene == "light_green_room":
            self.buttons["light_green_room_back"].place(x=375, y=650)
            if not self.picked_items.get("brown_key", False):
                self.buttons["brown_key"].place(x=192, y=470)

        elif scene == "corridor3":
            self.buttons["corridor3_left"].place(x=325, y=620)
            self.buttons["corridor3_forward"].place(x=375, y=590)
            self.buttons["corridor3_right"].place(x=425, y=620)
            self.buttons["corridor3_back"].place(x=375, y=650)

        elif scene == "purple_room":
            self.buttons["purple_room_back"].place(x=375, y=650)
            self.buttons["drawer"].place(x=575, y=445)

        elif scene == "brown_room":
            self.buttons["brown_room_back"].place(x=375, y=650)
            if not self.picked_items.get("phone_line", False):
                self.buttons["phone_line"].place(x=650, y=590)

        elif scene == "corridor4":
            self.buttons["corridor4_left"].place(x=325, y=640)
            self.buttons["corridor4_forward"].place(x=375, y=610)
            self.buttons["corridor4_right"].place(x=425, y=640)
            self.buttons["corridor4_back"].place(x=375, y=670)

        elif scene == "deep_green_room":
            self.buttons["deep_green_room_back"].place(x=375, y=650)
            if not self.picked_items.get("box", False):
                self.buttons["box"].place(x=550, y=410)

        elif scene == "orange_room":
            self.buttons["orange_room_back"].place(x=375, y=650)
            if not self.picked_items.get("drawer_key", False):
                self.buttons["drawer_key"].place(x=320, y=570)

        elif scene == "balcony":
            self.buttons["balcony_back"].place(x=375, y=650)
            if not self.picked_items.get("orange_key", False):
                self.buttons["orange_key"].place(x=200, y=550)

    # Hide other buttons
    def hide_buttons(self):
        for button in self.buttons.values():
            if button != self.buttons["view_inventory"]: # Exclude bag button
                button.place_forget()

    # Verify front door password
    def enter_password(self):
        password = simpledialog.askstring(" ", "Please enter the password: ")
        if password is None:
            return
        # User input may cause exceptions
        try:
            if password == "81643":
                self.change_scene("corridor1")
                messagebox.showinfo(" ", "Welcome to Doctor's house !")
            else:
                messagebox.showerror(" ", "Password error !")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

    # Remind at the door of the locked room
    def enter_door(self,color):
        messagebox.showwarning(" ", f"This door is locked. You need a {color} key !")

    # Display the bag
    def view_inventory(self):
        self.inventory_window = InventoryWindow(self, self.inventory) # Passing self as a SceneApp instance

    #Adjust image size
    def resize_image(self, image_path, size):
        try:
            with Image.open(image_path) as img:
                img.thumbnail(size, Image.Resampling.LANCZOS)
                img_tk = ImageTk.PhotoImage(img)
                return img_tk
        except FileNotFoundError: # the file does not exist and an exception is thrown
            messagebox.showerror("Error", f"File not found: {image_path}")
            return None
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
            return None

    # Pick up items
    def pick_item(self, item_type):
        messagebox.showinfo(" ", f"You found a {item_type.replace("_", " ")} !")
        self.inventory.append(item_type)
        self.buttons[item_type].place_forget()  # Hide the button
        self.picked_items[item_type] = True  # Mark as picked up
        self.log_user_action(f"Picked up {item_type.replace('_', ' ')}.") # Record when picking up items

    def pick_paper_airplane(self):
        messagebox.showwarning(" ", "The tree is too high for you to get the paper airplane !")

    def phone_wrong(self):
        messagebox.showwarning(" ", "The phone line is broken !")

    def drawer(self):
        messagebox.showwarning(" ", "This drawer is locked. You need a drawer key !")

    # Display the truth content in the last unlocked room(blue_room)
    def truth(self):
        truth_window = Toplevel(self.root)  # create a New Window
        truth_window.title("Truth") # title
        truth_window.geometry("900x500")  # size
        truth_window.resizable(False, False) # Changing the window size is not allowed
        truth_image = self.resize_image("真相.jpg", (900, 500))  # Load image
        label = tk.Label(truth_window, image=truth_image)  # Create a label to display the image
        label.image = truth_image # Maintain reference to images
        label.pack(expand=True) # Fill the entire window with tags

    # Log of user’s journey
    def log_user_action(self, action):
        with open("User's journey.txt", "a") as file:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"{timestamp} - {action}\n")

# Includes all content of the bag
class InventoryWindow:
    def __init__(self, scene_app, inventory):
        self.scene_app = scene_app # Holding a reference to a SceneApp instance
        self.inventory = inventory
        self.window = Toplevel(self.scene_app.root)
        self.window.title("Bag")
        self.window.geometry("400x400")
        self.window.resizable(False, False)
        self.draw_inventory()

    # If picked up, display in the bag
    def draw_inventory(self):
        for i, item in enumerate(self.inventory):
            if item == "stick":
                self.create_inventory_button("stick", "长木棍.png")
            elif item == "paper_airplane":
                self.create_inventory_button("paper_airplane", "纸飞机.png")
            elif item == "deep_green_key":
                self.create_inventory_button("deep_green_key", "深绿钥匙.png")
            elif item == "purple_key":
                self.create_inventory_button("purple_key", "紫钥匙.png")
            elif item == "brown_key":
                self.create_inventory_button("brown_key", "褐钥匙.png")
            elif item == "orange_key":
                self.create_inventory_button("orange_key", "橙钥匙.png")
            elif item == "drawer_key":
                self.create_inventory_button("drawer_key", "抽屉钥匙.png")
            elif item == "phone_line":
                self.create_inventory_button("phone_line", "电话线.png")
            elif item == "card":
                self.create_inventory_button("card", "信息卡.jpg")
            elif item == "diary":
                self.create_inventory_button("diary", "日记.png")
            elif item == "box":
                self.create_inventory_button("box", "盒子.png")
            elif item == "blue_key":
                self.create_inventory_button("blue_key", "蓝钥匙.png")
            else:
                continue

    # Create item buttons to use in the bag
    def create_inventory_button(self, item, image_path):
        image = self.scene_app.resize_image(image_path, (70, 70)) # Set image size
        button = tk.Button(self.window, image=image, command=lambda: self.use_item(item))
        button.image = image
        button.grid(row=(self.inventory.index(item) // 4), column=(self.inventory.index(item) % 4), padx=10, pady=10) # Grid layout with 4 columns

    # Operation of using items
    def use_item(self, item):
        if item == "stick":
            if self.scene_app.current_scene == "yard":
                messagebox.showinfo(" ", "You used the stick.")
                messagebox.showinfo(" ", "You got the paper airplane.")
                self.inventory.append("paper_airplane")
                self.scene_app.buttons["paper_airplane"].place_forget()
                self.scene_app.picked_items["paper_airplane"] = True
            else:
                messagebox.showwarning(" ", "It is not valid for use here !")
        elif item == "paper_airplane":
            paper_airplane_window = Toplevel(self.scene_app.root)
            paper_airplane_window.title("Paper Airplane")
            paper_airplane_window.geometry("600x600")
            paper_airplane_window.resizable(False, False)
            paper_airplane_image = self.scene_app.resize_image("纸飞机内容.jpg", (600, 600))
            label = tk.Label(paper_airplane_window, image=paper_airplane_image)
            label.image = paper_airplane_image
            label.pack(expand=True)
        elif item == "deep_green_key":
            self.use_key("deep_green_key", "corridor4", "deep_green_room")
        elif item == "purple_key":
            self.use_key("purple_key", "corridor3", "purple_room")
        elif item == "brown_key":
            self.use_key("brown_key", "corridor3", "brown_room")
        elif item == "orange_key":
            self.use_key("orange_key", "corridor4", "orange_room")
        elif item == "blue_key":
            self.use_key("blue_key", "corridor1", "blue_room")
        elif item == "drawer_key":
            if self.scene_app.current_scene == "purple_room":
                messagebox.showinfo(" ", f"You used the drawer key.")
                messagebox.showinfo(" ", f"You got a diary.")
                self.inventory.append("diary")
            else:
                messagebox.showwarning(" ", "It is not valid for use here !")
        elif item == "phone_line":
            if self.scene_app.current_scene == "grey_room":
                messagebox.showinfo(" ", "The phone went through.")
                messagebox.showinfo(" ", "You got a card.")
                self.inventory.append("card")
            else:
                messagebox.showwarning(" ", "It is not valid for use here !")
        elif item == "card":
            card_window = Toplevel(self.scene_app.root)
            card_window.title("Card")
            card_window.geometry("500x500")
            card_window.resizable(False, False)
            card_image = self.scene_app.resize_image("信息卡.jpg", (500, 500))
            label = tk.Label(card_window, image=card_image)
            label.image = card_image
            label.pack(expand=True)
        elif item == "diary":
            diary_window = Toplevel(self.scene_app.root)
            diary_window.title("Diary")
            diary_window.geometry("900x500")
            diary_window.resizable(False, False)
            diary_image = self.scene_app.resize_image("日记内容.jpg", (900, 500))
            label = tk.Label(diary_window, image=diary_image)
            label.image = diary_image
            label.pack(expand=True)
        elif item == "box":
            password = simpledialog.askstring(" ", "Please enter the password(4 letters and 4 numbers): ")
            if password is None:
                return
            try:
            # User input may cause exceptions
                if password == "Time0101":
                    messagebox.showinfo(" ", "You opened the box.")
                    messagebox.showinfo(" ", "You got a blue key.")
                    self.inventory.append("blue_key")
                else:
                    messagebox.showerror(" ", "Password error !")
            except Exception as e:
                messagebox.showerror("Error", f"An error occurred: {str(e)}")

        self.scene_app.log_user_action(f"Used {item.replace('_', ' ')}.") # Record when using items

        self.window.destroy() # Close the bag window after using the item

    # Operation of using keys
    def use_key(self, item, current_scene, target_scene):
        if self.scene_app.current_scene == current_scene:
            messagebox.showinfo(" ", f"You used the {item.replace("_", " ")}.")
            self.scene_app.change_scene(target_scene)
            messagebox.showinfo(" ", f"You are in the {target_scene.replace("_", " ")}.")
        else:
            messagebox.showwarning(" ", "It is not valid for use here !")

def main():
    try:
    # Universal exception handling to capture exceptions
        root = tk.Tk()
        app = SceneApp(root)
        root.mainloop()
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    main()