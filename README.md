# Cloudinary Bulk Upload Tool

A Python application for bulk uploading images to Cloudinary with a GUI interface. Features multithreaded uploads, progress tracking, and automatic URL export to CSV and Excel.

## Features

- 🚀 **Multithreaded Uploads** - Fast concurrent uploads using 10 threads
- 📊 **Progress Tracking** - Real-time UI updates showing upload progress
- 💾 **Export URLs** - Automatically saves uploaded URLs to CSV and Excel files
- 🖥️ **GUI Interface** - User-friendly Tkinter interface
- 📁 **Folder Organization** - Organize uploads in Cloudinary folders

## Prerequisites

- Python 3.7+
- Cloudinary account (free tier available at https://cloudinary.com)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/cloudinary-bulk-uploader.git
cd cloudinary-bulk-uploader
```

2. Create a virtual environment:
```bash
python -m venv .venv

# On Windows
.venv\Scripts\activate

# On macOS/Linux
source .venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Fill in your Cloudinary credentials
   ```bash
   cp .env.example .env
   ```

5. Get your Cloudinary credentials from [https://cloudinary.com/console](https://cloudinary.com/console)

## Usage

1. Activate the virtual environment (if not already active)
2. Run the application:
```bash
python main.py
```

3. In the GUI:
   - Click "Start Upload" to select a folder with images
   - Enter a Cloudinary folder name for organization
   - Monitor the progress in the status bar
   - URLs are automatically saved to `output/` folder

## Project Structure

```
.
├── src/                      # Source code
│   ├── __init__.py
│   ├── gui.py               # GUI application
│   ├── upload_manager.py    # Multithreaded upload handler
│   ├── cloudinary_utils.py  # Cloudinary API utilities
│   └── file_utils.py        # File I/O utilities
├── config/                   # Configuration
│   └── __init__.py
├── output/                   # Generated output files (URLs)
├── main.py                  # Application entry point
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## Configuration

Edit the following in `config/__init__.py` if needed:

- `NUM_THREADS` - Number of concurrent upload threads (default: 10)
- `DEFAULT_CLOUD_FOLDER` - Default Cloudinary folder name
- `OUTPUT_DIRECTORY` - Output directory for generated files

## Output Files

Generated files are saved in the `output/` directory:
- `urls.csv` - URLs in CSV format
- `urls.xlsx` - URLs in Excel format

## Environment Variables

| Variable | Description |
|----------|-------------|
| `CLOUDINARY_CLOUD_NAME` | Your Cloudinary cloud name |
| `CLOUDINARY_API_KEY` | Your Cloudinary API key |
| `CLOUDINARY_API_SECRET` | Your Cloudinary API secret |

## Security

⚠️ **Important:** Never commit `.env` files to version control. The `.env.example` file shows the required variables - users should create their own `.env` file with their credentials.

## Requirements

See `requirements.txt` for all dependencies:
- cloudinary
- pandas
- openpyxl
- python-dotenv

## License

This project is open source and available under the MIT License.

## Support

For issues with Cloudinary, visit: https://cloudinary.com/documentation
