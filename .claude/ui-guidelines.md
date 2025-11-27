# UI Development Guidelines

## PyQt5 Widget Development

### Widget Structure

All UI widgets follow this pattern:

```python
from PyQt5.QtWidgets import QWidget, QVBoxLayout
from PyQt5.QtCore import pyqtSignal

class MyWidget(QWidget):
    # Define signals at class level
    some_event = pyqtSignal(str)  # Signal with string parameter

    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
        self.connect_signals()

    def init_ui(self):
        """Initialize UI components."""
        layout = QVBoxLayout()
        # Add widgets to layout
        self.setLayout(layout)

    def connect_signals(self):
        """Connect signals and slots."""
        # Connect widget signals to methods
        pass
```

### Signal/Slot Pattern

**Signals** - Emitted when something happens:
```python
class TodoWidget(QWidget):
    todo_added = pyqtSignal(dict)  # Emit when todo created

    def add_todo(self):
        todo_data = {...}
        self.todo_added.emit(todo_data)  # Notify listeners
```

**Slots** - Methods that respond to signals:
```python
def __init__(self):
    self.todo_widget = TodoWidget()
    self.todo_widget.todo_added.connect(self.on_todo_added)  # Connect

def on_todo_added(self, todo_data):
    """Handle todo addition."""
    # Respond to signal
```

### Layout Management

Use appropriate layouts:
- `QVBoxLayout` - Vertical stacking
- `QHBoxLayout` - Horizontal arrangement
- `QGridLayout` - Grid positioning
- `QFormLayout` - Form-style (label: input)

```python
def init_ui(self):
    layout = QVBoxLayout()

    # Add widgets
    layout.addWidget(self.title_label)
    layout.addWidget(self.input_field)
    layout.addStretch()  # Push content up

    self.setLayout(layout)
```

### Widget Sizing

```python
# Fixed size
widget.setFixedSize(200, 100)
widget.setFixedWidth(200)
widget.setFixedHeight(100)

# Minimum/Maximum
widget.setMinimumSize(100, 50)
widget.setMaximumSize(500, 300)

# Size policy
from PyQt5.QtWidgets import QSizePolicy
widget.setSizePolicy(
    QSizePolicy.Expanding,  # Horizontal
    QSizePolicy.Fixed       # Vertical
)
```

## Styling with QSS

### Theme Files

- **Light theme**: `resources/styles/light.qss`
- **Dark theme**: `resources/styles/dark.qss`

Both must have matching selectors for consistency.

### QSS Syntax

Similar to CSS:

```css
/* Widget-wide styling */
QPushButton {
    background-color: #4CAF50;
    color: white;
    border: none;
    border-radius: 4px;
    padding: 8px 16px;
    font-size: 14px;
}

/* Hover state */
QPushButton:hover {
    background-color: #45a049;
}

/* Pressed state */
QPushButton:pressed {
    background-color: #3d8b40;
}

/* Disabled state */
QPushButton:disabled {
    background-color: #cccccc;
    color: #666666;
}

/* Object-specific styling using objectName */
#primaryButton {
    background-color: #2196F3;
}
```

### Setting Object Names

```python
button = QPushButton("Click Me")
button.setObjectName("primaryButton")  # Allows #primaryButton selector in QSS
```

### Inline Styling

For widget-specific styles:
```python
widget.setStyleSheet("""
    background-color: #f0f0f0;
    border: 1px solid #ccc;
    border-radius: 4px;
""")
```

### Current Theme Structure

**Light Theme** uses:
- Background: `#f5f5f5`
- Widget background: `#ffffff`
- Primary color: `#4CAF50`
- Text: `#333333`
- Borders: `#ddd`

**Dark Theme** uses:
- Background: `#2b2b2b`
- Widget background: `#3c3c3c`
- Primary color: `#4CAF50`
- Text: `#e0e0e0`
- Borders: `#555`

## Common Widgets

### Buttons

```python
from PyQt5.QtWidgets import QPushButton

button = QPushButton("Click Me")
button.clicked.connect(self.on_button_click)
button.setEnabled(True)  # Enable/disable
```

### Text Input

```python
from PyQt5.QtWidgets import QLineEdit, QTextEdit

# Single line
line_edit = QLineEdit()
line_edit.setPlaceholderText("Enter text...")
line_edit.textChanged.connect(self.on_text_changed)

# Multi-line
text_edit = QTextEdit()
text_edit.setPlaceholderText("Enter description...")
```

### Combo Box (Dropdown)

```python
from PyQt5.QtWidgets import QComboBox

combo = QComboBox()
combo.addItems(["Option 1", "Option 2", "Option 3"])
combo.currentTextChanged.connect(self.on_selection_changed)

# Get/Set selection
combo.setCurrentText("Option 2")
selected = combo.currentText()
```

### Date Picker

```python
from PyQt5.QtWidgets import QDateEdit
from PyQt5.QtCore import QDate

date_edit = QDateEdit()
date_edit.setDate(QDate.currentDate())
date_edit.setCalendarPopup(True)  # Show calendar widget
date_edit.dateChanged.connect(self.on_date_changed)
```

### Progress Bar

```python
from PyQt5.QtWidgets import QProgressBar

progress = QProgressBar()
progress.setRange(0, 100)
progress.setValue(50)  # 50%
progress.setFormat("%p%")  # Show percentage
```

### List Widget

```python
from PyQt5.QtWidgets import QListWidget, QListWidgetItem

list_widget = QListWidget()
item = QListWidgetItem("Item text")
list_widget.addItem(item)
list_widget.itemClicked.connect(self.on_item_clicked)
```

### Table Widget

```python
from PyQt5.QtWidgets import QTableWidget, QTableWidgetItem

table = QTableWidget()
table.setRowCount(3)
table.setColumnCount(2)
table.setHorizontalHeaderLabels(["Column 1", "Column 2"])

# Add data
table.setItem(0, 0, QTableWidgetItem("Data"))
```

### Checkbox

```python
from PyQt5.QtWidgets import QCheckBox

checkbox = QCheckBox("Enable feature")
checkbox.setChecked(True)
checkbox.stateChanged.connect(self.on_checkbox_changed)
```

### Radio Buttons

```python
from PyQt5.QtWidgets import QRadioButton, QButtonGroup

radio1 = QRadioButton("Option 1")
radio2 = QRadioButton("Option 2")

# Group them (only one can be selected)
button_group = QButtonGroup()
button_group.addButton(radio1)
button_group.addButton(radio2)

radio1.setChecked(True)
```

## Dialogs and Messages

### Message Box

```python
from PyQt5.QtWidgets import QMessageBox

# Information
QMessageBox.information(self, "Title", "Message text")

# Warning
QMessageBox.warning(self, "Warning", "Warning message")

# Error
QMessageBox.critical(self, "Error", "Error message")

# Question (with Yes/No buttons)
reply = QMessageBox.question(
    self,
    "Confirm",
    "Are you sure?",
    QMessageBox.Yes | QMessageBox.No
)
if reply == QMessageBox.Yes:
    # User clicked Yes
    pass
```

### Custom Dialog

```python
from PyQt5.QtWidgets import QDialog, QDialogButtonBox

class MyDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Dialog Title")
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()

        # Add widgets

        # Standard buttons
        buttons = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        self.setLayout(layout)

# Usage
dialog = MyDialog(self)
if dialog.exec_() == QDialog.Accepted:
    # User clicked OK
    pass
```

## Threading and Background Tasks

### Using QTimer for Periodic Tasks

```python
from PyQt5.QtCore import QTimer

class MyWidget(QWidget):
    def __init__(self):
        super().__init__()

        # Create timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_display)
        self.timer.start(1000)  # Trigger every 1000ms (1 second)

    def update_display(self):
        """Called every second."""
        # Update UI
        pass
```

### Background Threads (for long operations)

```python
from PyQt5.QtCore import QThread, pyqtSignal

class WorkerThread(QThread):
    finished = pyqtSignal(dict)  # Signal when done
    progress = pyqtSignal(int)   # Signal for progress updates

    def run(self):
        """This runs in background thread."""
        # Do long operation
        for i in range(100):
            # Some work
            self.progress.emit(i)  # Update progress

        result = {"status": "complete"}
        self.finished.emit(result)

# Usage in widget
class MyWidget(QWidget):
    def start_work(self):
        self.worker = WorkerThread()
        self.worker.finished.connect(self.on_work_finished)
        self.worker.progress.connect(self.on_progress)
        self.worker.start()

    def on_work_finished(self, result):
        """Runs on main thread."""
        # Update UI with results
        pass
```

**Important**: Never update UI directly from worker thread. Always use signals.

## Main Window Integration

### Adding a New Tab

In `src/ui/main_window.py`:

```python
def init_ui(self):
    # ... existing code ...

    # Create your widget
    my_widget = MyWidget()

    # Add as tab
    self.tabs.addTab(my_widget, "Tab Name")
```

### System Tray Actions

In `src/ui/system_tray.py`:

```python
def create_menu(self):
    menu = QMenu()

    # Add custom action
    my_action = menu.addAction("My Action")
    my_action.triggered.connect(self.on_my_action)

    return menu
```

## Best Practices

### 1. Separate UI from Logic

Don't:
```python
class TodoWidget(QWidget):
    def add_todo(self):
        # Database operation in UI code - BAD
        Todo.create(title=self.title_input.text())
```

Do:
```python
class TodoWidget(QWidget):
    todo_added = pyqtSignal(dict)  # Signal

    def add_todo(self):
        todo_data = {
            'title': self.title_input.text(),
            'priority': self.priority_combo.currentText()
        }
        self.todo_added.emit(todo_data)  # Let service handle it
```

### 2. Clean Up Resources

```python
def closeEvent(self, event):
    """Called when widget is closed."""
    # Stop timers
    if hasattr(self, 'timer'):
        self.timer.stop()

    # Disconnect signals
    # Clean up resources

    event.accept()
```

### 3. Responsive UI

- Never block the UI thread with long operations
- Use QThread for background work
- Show progress indicators for long tasks
- Disable buttons during processing

### 4. User Feedback

- Show loading indicators
- Display success/error messages
- Validate input before processing
- Provide helpful error messages

### 5. Accessibility

- Set meaningful tooltips
- Use keyboard shortcuts
- Ensure good contrast in themes
- Logical tab order

```python
button.setToolTip("Click to add a new todo")
button.setShortcut("Ctrl+N")
```

## Testing UI Changes

### Manual Testing Checklist

- [ ] Widget displays correctly
- [ ] All buttons are clickable
- [ ] Input fields accept text
- [ ] Signals emit correctly
- [ ] Layout adjusts to window resize
- [ ] Light theme looks good
- [ ] Dark theme looks good
- [ ] No console errors/warnings
- [ ] Tooltips display properly
- [ ] Keyboard shortcuts work

### Common Issues

1. **Widget not showing**: Check if added to layout
2. **Signal not firing**: Check connection syntax
3. **Layout too large**: Use setStretch() or size policies
4. **Styling not applying**: Check QSS syntax and selectors
5. **UI freezing**: Long operation on main thread (use QThread)

## Quick Reference

### Common Imports

```python
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QPushButton, QLabel, QLineEdit, QTextEdit,
    QComboBox, QCheckBox, QRadioButton,
    QListWidget, QTableWidget,
    QMessageBox, QDialog, QDialogButtonBox,
    QProgressBar, QDateEdit, QSpinBox
)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer, QThread, QDate
from PyQt5.QtGui import QIcon, QFont, QColor
```

### Size Policies

- `Fixed` - Fixed size, won't grow/shrink
- `Minimum` - Can grow but not shrink below minimum
- `Maximum` - Can shrink but not grow beyond maximum
- `Preferred` - Can grow and shrink (default)
- `Expanding` - Tries to take as much space as possible
- `MinimumExpanding` - Like expanding but with minimum size
- `Ignored` - Ignores size hint

### Alignment Flags

```python
from PyQt5.QtCore import Qt

layout.addWidget(widget, alignment=Qt.AlignCenter)
layout.addWidget(widget, alignment=Qt.AlignLeft | Qt.AlignTop)

# Common alignments
Qt.AlignLeft
Qt.AlignRight
Qt.AlignCenter
Qt.AlignTop
Qt.AlignBottom
Qt.AlignVCenter  # Vertical center
Qt.AlignHCenter  # Horizontal center
```
