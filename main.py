"""
Main entry point for Cloudinary Bulk Upload Tool
"""

import sys
import tkinter as tk
from config import Config
from src.gui import CloudinaryUploadGUI


def main():
    """Main application entry point"""
    try:
        # Validate configuration
        Config.validate()
        
        # Initialize and run GUI
        root = tk.Tk()
        app = CloudinaryUploadGUI(root, num_threads=Config.NUM_THREADS)
        root.mainloop()
        
    except ValueError as e:
        print(f"Configuration Error: {str(e)}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
