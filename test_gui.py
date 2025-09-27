#!/usr/bin/env python3
import sys

print("Testing GUI components...")

# Test 1: Basic tkinter
try:
    import tkinter as tk
    print("✓ tkinter imported successfully")
    
    # Try to create a basic window
    root = tk.Tk()
    root.withdraw()  # Hide it immediately
    print("✓ Basic tkinter window creation works")
    root.destroy()
    
except Exception as e:
    print(f"✗ Basic tkinter failed: {e}")
    sys.exit(1)

# Test 2: CustomTkinter without themes
try:
    import customtkinter as ctk
    print("✓ customtkinter imported successfully")
    
    # Try without setting any themes first
    window = ctk.CTk()
    window.withdraw()  # Hide immediately
    print("✓ customtkinter window creation works without themes")
    window.destroy()
    
except Exception as e:
    print(f"✗ customtkinter without themes failed: {e}")

# Test 3: CustomTkinter with themes
try:
    ctk.set_appearance_mode("Light")
    ctk.set_default_color_theme("blue")
    print("✓ Theme setting works")
    
    window = ctk.CTk()
    window.withdraw()
    print("✓ customtkinter with themes works")
    window.destroy()
    
except Exception as e:
    print(f"✗ customtkinter with themes failed: {e}")

print("GUI test completed!")