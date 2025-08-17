# Funny Arab Keyboard

A Python-based keyboard sound effects application that adds audio feedback to your typing experience. This project creates a system tray application that plays different sound effects for various keyboard actions.

## Features

- **Sound Effects**: Different audio feedback for various key types
  - Normal keys (alphanumeric): Standard key sound
  - Special keys (backspace, enter, space): Unique sounds for each
  - Function keys: Different sounds when combined with Fn key
  - Modifier keys: Distinct audio feedback
  - Navigation keys: Special sound effects

- **System Tray Integration**: Runs in the background with a system tray icon
- **Global Keyboard Monitoring**: Captures all keyboard input across the system
- **Single Instance Protection**: Prevents multiple instances from running simultaneously
- **Easy Exit**: Press ESC key or use system tray menu to stop the application

## Requirements

- Python 3.6 or higher
- Windows operating system
- Audio output capability

## Dependencies

- `pygame` (2.5.2) - Audio playback
- `pynput` (1.7.6) - Keyboard input monitoring
- `pystray` (0.19.4) - System tray functionality
- `Pillow` (10.0.1) - Image processing for tray icon

## Installation

1. **Clone or download** this repository to your local machine
2. **Navigate** to the project directory in your terminal or command prompt
3. **Install dependencies** by running:
   ```
   pip install -r requirements.txt (for coolsies B)))
   or you can just run the run.bat (LAME)
   ```

## Usage

### Quick Start
1. Double-click `run.bat` to automatically install dependencies and start the application
2. The application will run in the background with a system tray icon
3. Start typing to hear the sound effects

### Manual Start
1. Open a terminal or command prompt in the project directory
2. Run the application:
   ```
   python main.py
   ```
3. The application will start and appear in your system tray

### Stopping the Application
- **Method 1**: Press the ESC key
- **Method 2**: Right-click the system tray icon and select "Exit"

## Sound Configuration

The application uses different sound files located in the `sounds/` directory:
- `key_backspace.mp3` - Backspace, delete, and special key sounds
- `key_enter.mp3` - Enter key sound
- `key_space.mp3` - Space bar and Fn+F key sounds
- `key_normal.mp3` - Regular alphanumeric keys and navigation keys

## Startup Options

### Add to Windows Startup
- Double-click `add_to_startup.reg` to automatically start the application when Windows boots

### Remove from Windows Startup
- Double-click `remove_from_startup.reg` to remove the application from Windows startup

## Technical Details

- **Lock File**: Uses `funny_keyboard.lock` to prevent multiple instances
- **Background Processing**: Runs keyboard monitoring in a separate thread
- **Audio Management**: Initializes pygame mixer for sound playback
- **Key Detection**: Monitors both key press and release events

## Troubleshooting

- **No Sound**: Check your system audio settings and ensure the sound files are present in the `sounds/` directory
- **Application Won't Start**: Ensure no other instance is running and check Python installation
- **Permission Issues**: Run as administrator if keyboard monitoring is blocked

## Project Structure

```
Funny-Arab-Keyboard/
├── main.py                 # Main application file
├── requirements.txt        # Python dependencies
├── run.bat                # Windows batch file for easy execution
├── add_to_startup.reg     # Registry file to add to startup
├── remove_from_startup.reg # Registry file to remove from startup
├── sounds/                # Audio files directory
│   ├── key_backspace.mp3
│   ├── key_enter.mp3
│   ├── key_space.mp3
│   └── key_normal.mp3
└── README.md              # This file
```

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the project.

## Support

For issues or questions, please check the troubleshooting section above or create an issue in the project repository.
