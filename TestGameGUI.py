import unittest
from unittest.mock import patch
from tkinter import Tk
from GameGUI import SceneApp, InventoryWindow

class TestSceneApp(unittest.TestCase):
    # Initialize the testing environment
    def setUp(self):
        self.root = Tk()
        self.app = SceneApp(self.root)
        self.app.start_game()
        self.inventory = []
        self.inventory_window = InventoryWindow(self.app, self.inventory)

    # Clean up the testing environment
    def tearDown(self):
        self.root.destroy()

    def test_change_scene(self):
        self.app.change_scene("yard")
        self.assertEqual(self.app.current_scene, "yard")

    # Test the input of the correct password
    @patch('tkinter.simpledialog.askstring', return_value='81643')
    def test_entry_password(self, mock_askstring):
        self.app.enter_password()
        mock_askstring.assert_called_once()
        self.assertEqual(self.app.current_scene, "corridor1")

    # Test the input of the wrong password
    @patch('tkinter.simpledialog.askstring', return_value='12345')
    def test_entry_wrong_password(self, mock_askstring):
        self.app.enter_password()
        mock_askstring.assert_called_once()
        self.assertEqual(self.app.current_scene, "front_door")

    def test_pick_item(self):
        self.app.pick_item("stick")
        self.assertIn("stick", self.app.inventory)
        self.assertTrue(self.app.picked_items["stick"])


class TestInventoryWindow(unittest.TestCase):
    def setUp(self):
        self.root = Tk()
        self.scene_app = SceneApp(self.root)
        self.inventory = ['stick']  # Preset some items
        self.window = InventoryWindow(self.scene_app, self.inventory)

    def tearDown(self):
        self.root.destroy()

    def test_init(self):
        self.assertEqual(self.window.scene_app, self.scene_app)
        self.assertEqual(self.window.inventory, self.inventory)
        self.assertIsNotNone(self.window.window)

    @patch('GameGUI.tk.Button')
    def test_draw_inventory(self, mock_button):
        self.window.draw_inventory()
        self.assertEqual(mock_button.call_count, len(self.inventory))

    @patch('GameGUI.InventoryWindow.create_inventory_button')
    def test_create_inventory_button(self, mock_create_button):
        item = 'stick'
        image_path = '长木棍.png'
        self.window.create_inventory_button(item, image_path)
        mock_create_button.assert_called_with(item, image_path)

    @patch('GameGUI.messagebox.showinfo')
    def test_use_stick(self, mock_showinfo):
        self.scene_app.change_scene("yard") #Assuming the scene is yard
        self.inventory.append("stick")  #Assuming the stick is already in the bag
        self.window.use_item("stick")
        mock_showinfo.assert_any_call(" ", "You used the stick.")
        mock_showinfo.assert_any_call(" ", "You got the paper airplane.")
        self.assertIn("paper_airplane", self.inventory)

    @patch('GameGUI.messagebox.showinfo')
    def test_use_key(self, mock_showinfo):
        self.scene_app.change_scene("corridor4")
        self.inventory.append("deep_green_key")
        self.window.use_item("deep_green_key")
        self.assertEqual(self.scene_app.current_scene, "deep_green_room")
        mock_showinfo.assert_any_call(" ", "You used the deep green key.")
        mock_showinfo.assert_any_call(" ", "You are in the deep green room.")

    @patch('GameGUI.messagebox.showinfo')
    def test_use_drawer_key(self, mock_showinfo):
        self.scene_app.change_scene("purple_room")
        self.inventory.append("drawer_key")
        self.window.use_item("drawer_key")
        mock_showinfo.assert_any_call(" ", "You used the drawer key.")
        mock_showinfo.assert_any_call(" ", "You got a diary.")
        self.assertIn("diary", self.inventory)

    @patch('GameGUI.messagebox.showinfo')
    def test_use_phone_line(self, mock_showinfo):
        self.scene_app.change_scene("grey_room")
        self.inventory.append("phone_line")
        self.window.use_item("phone_line")
        mock_showinfo.assert_any_call(" ", "The phone went through.")
        mock_showinfo.assert_any_call(" ", "You got a card.")
        self.assertIn("card", self.inventory)

    @patch('tkinter.simpledialog.askstring', return_value='Time0101')
    @patch('tkinter.messagebox.showinfo')
    def test_use_box_with_correct_password(self, mock_showinfo, mock_askstring):
        self.inventory.append("box")
        self.window.use_item("box")
        # Verify if a password input dialog box pops up
        mock_askstring.assert_called_once()
        #Verify if the correct information is displayed
        mock_showinfo.assert_any_call(" ", "You opened the box.")
        mock_showinfo.assert_any_call(" ", "You got a blue key.")
        #Verify if the blue key has been in the bag
        self.assertIn("blue_key", self.inventory)

    @patch('tkinter.simpledialog.askstring', return_value='12345')
    @patch('tkinter.messagebox.showerror')
    def test_use_box_with_incorrect_password(self, mock_showerror, mock_askstring):
        self.inventory.append("box")
        self.window.use_item("box")
        #Verify if a password input dialog box pops up
        mock_askstring.assert_called_once()
        # Verify if error messages are displayed
        mock_showerror.assert_called_once()
        self.assertEqual(mock_showerror.call_args[0][0], " ")
        self.assertEqual(mock_showerror.call_args[0][1], "Password error !")
        # Verify if the blue key has not been in the bag
        self.assertNotIn("blue_key", self.inventory)

if __name__ == '__main__':
    unittest.main()