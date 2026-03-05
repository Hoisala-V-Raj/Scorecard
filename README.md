# Scorecard Application

A simple, interactive scorecard web application to track participant scores with comments.

## Features

✨ **Add Participants** - Easily add new participants by name
📊 **Score Management** - Increment/decrement scores with + and - buttons
💬 **Comments Section** - Add extra notes and comments for each participant
💾 **Local Storage** - All data is automatically saved to your browser's local storage
🎨 **Modern UI** - Clean, responsive design with a beautiful gradient background
🔄 **Real-time Updates** - All changes update instantly

## How to Run

### Option 1: Using Python (Recommended)

1. Open Command Prompt or PowerShell
2. Navigate to the scorecard folder:
   ```bash
   cd C:\Users\hoisa\OneDrive\Desktop\Scorecard
   ```
3. Run the server:
   ```bash
   python server.py
   ```
4. Your browser should automatically open to http://localhost:8000
5. If not, manually navigate to http://localhost:8000

### Option 2: Direct File Opening

Simply double-click `index.html` to open it directly in your browser. The app will work the same way!

## Usage

1. **Add a Participant**: Type a name in the input field and click "Add Participant" or press Enter
2. **Manage Score**: Click the **+ Add** button to increase score or **- Remove** to decrease
3. **Add Comments**: Type notes in the comments section below each participant
4. **Delete Participant**: Click the × button to remove a participant
5. **Your data is automatically saved** - Refresh the page and your data will still be there

## Tips

- Scores can be negative
- Comments are optional
- All data is stored locally in your browser (no server needed)
