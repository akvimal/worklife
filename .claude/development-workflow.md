# Development Workflow Guide

## Getting Started

### Initial Setup

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
venv\Scripts\activate  # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run application
python src/main.py
```

### First Time Running

On first run, the application will:
1. Create `%APPDATA%\WorkHealthManager\` directory
2. Initialize `workhealth.db` database
3. Create `config.json` with default settings
4. Display main window

## Development Environment

### Required Tools

- Python 3.8+
- Virtual environment (venv)
- Text editor / IDE (VS Code, PyCharm, etc.)
- SQLite browser (optional, for database inspection)

### Recommended IDE Setup

**VS Code Extensions:**
- Python
- Pylance
- PyQt5 snippets (if available)

**PyCharm:**
- Built-in Python support is excellent
- Qt Designer integration available

## Code Organization

### Adding a New Feature

#### 1. Plan the Feature

Identify which layers are affected:
- Database: Need new model or fields?
- Service: Need new business logic?
- UI: Need new widgets or dialogs?

#### 2. Database Changes (if needed)

**Add new model:**
```bash
# Create new file: src/models/my_model.py
```

```python
from src.models.database import BaseModel
from peewee import CharField, IntegerField, DateTimeField
from datetime import datetime

class MyModel(BaseModel):
    name = CharField(max_length=100)
    value = IntegerField(default=0)
    created_at = DateTimeField(default=datetime.now)

    class Meta:
        table_name = 'my_table'
```

**Update database initialization:**
```python
# In src/models/database.py
from src.models.my_model import MyModel

def init_database():
    # ...
    db.create_tables([Todo, HealthLog, PomodoroSession, Settings, MyModel], safe=True)
```

**Test database changes:**
```python
# Run app once to create table
python src/main.py

# Verify in database
sqlite3 %APPDATA%\WorkHealthManager\workhealth.db
.schema my_table
```

#### 3. Service Layer (if needed)

**Create service:**
```bash
# Create file: src/services/my_service.py
```

```python
from PyQt5.QtCore import QObject, pyqtSignal

class MyService(QObject):
    data_changed = pyqtSignal(dict)

    def __init__(self):
        super().__init__()

    def process_data(self, input_data):
        # Business logic here
        result = {...}
        self.data_changed.emit(result)
        return result
```

**Register service:**
```python
# In src/main.py, init_services()
self.my_service = MyService()

# Add to services dict
self.main_window.services = {
    # ...existing services...
    'my_service': self.my_service
}
```

#### 4. UI Widget

**Create widget:**
```bash
# Create file: src/ui/my_widget.py
```

```python
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel
from PyQt5.QtCore import pyqtSignal

class MyWidget(QWidget):
    def __init__(self, my_service, parent=None):
        super().__init__(parent)
        self.my_service = my_service
        self.init_ui()
        self.connect_signals()

    def init_ui(self):
        layout = QVBoxLayout()

        self.label = QLabel("My Feature")
        layout.addWidget(self.label)

        self.button = QPushButton("Do Something")
        layout.addWidget(self.button)

        self.setLayout(layout)

    def connect_signals(self):
        self.button.clicked.connect(self.on_button_click)
        self.my_service.data_changed.connect(self.on_data_changed)

    def on_button_click(self):
        self.my_service.process_data({"action": "click"})

    def on_data_changed(self, data):
        self.label.setText(f"Updated: {data}")
```

**Add to main window:**
```python
# In src/ui/main_window.py
from src.ui.my_widget import MyWidget

def init_ui(self):
    # ...existing code...

    # Create widget
    my_widget = MyWidget(self.services.get('my_service'))

    # Add as tab
    self.tabs.addTab(my_widget, "My Feature")
```

#### 5. Test the Feature

Manual testing checklist:
- [ ] Widget displays correctly
- [ ] All interactions work
- [ ] Data saves to database
- [ ] Service logic executes correctly
- [ ] Light theme looks good
- [ ] Dark theme looks good
- [ ] No console errors

#### 6. Update Documentation

Update relevant files:
- README.md (if user-facing feature)
- PROJECT_SUMMARY.md (feature list)
- Comments in code

## Testing Strategy

### Manual Testing

Currently the primary testing method.

**Testing Checklist Template:**

```markdown
## Feature: [Feature Name]

### Basic Functionality
- [ ] Feature loads without errors
- [ ] All buttons are clickable
- [ ] All inputs accept data
- [ ] Expected behavior occurs

### Data Persistence
- [ ] Data saves correctly
- [ ] Data loads on app restart
- [ ] No data corruption

### UI/UX
- [ ] Light theme correct
- [ ] Dark theme correct
- [ ] Responsive layout
- [ ] No visual glitches

### Edge Cases
- [ ] Empty data handling
- [ ] Invalid input handling
- [ ] Maximum values
- [ ] Minimum values

### Integration
- [ ] Works with other features
- [ ] No conflicts
- [ ] Signals/slots connected
```

### Database Testing

**Test database operations:**

```python
# Create a test script: test_db.py
from src.models.database import init_database
from src.models.todo import Todo
from datetime import datetime

init_database()

# Test create
todo = Todo.create(title="Test", priority="high")
print(f"Created: {todo.id}")

# Test read
todos = Todo.select()
print(f"Count: {todos.count()}")

# Test update
todo.completed = True
todo.save()
print(f"Updated: {todo.completed}")

# Test delete
todo.delete_instance()
print("Deleted")
```

### Service Testing

**Test service logic:**

```python
# test_service.py
from src.services.statistics_service import StatisticsService

# Test with sample data
stats = {
    'todos_completed': 5,
    'focus_time_minutes': 100,
    'water_intake': 6,
    'breaks_taken': 8
}

score = StatisticsService.calculate_productivity_score(stats)
print(f"Score: {score}")  # Should be ~86

# Test edge cases
empty_stats = {
    'todos_completed': 0,
    'focus_time_minutes': 0,
    'water_intake': 0,
    'breaks_taken': 0
}

score = StatisticsService.calculate_productivity_score(empty_stats)
print(f"Empty score: {score}")  # Should be 0
```

## Debugging

### Common Issues and Solutions

#### 1. Application Won't Start

**Symptom:** Crashes immediately or shows error

**Debug:**
```bash
# Run with console to see errors
python src/main.py

# Check Python version
python --version  # Should be 3.8+

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

#### 2. Database Errors

**Symptom:** "Table doesn't exist" or "Database is locked"

**Debug:**
```bash
# Check if database exists
dir %APPDATA%\WorkHealthManager

# Delete and recreate (will lose data!)
del %APPDATA%\WorkHealthManager\workhealth.db
python src/main.py

# Check for multiple app instances
tasklist | findstr python
```

#### 3. UI Not Updating

**Symptom:** Changes don't appear, widgets frozen

**Debug:**
- Check if signals are connected
- Verify slot methods are called (add print statements)
- Ensure updates on main thread (not background thread)
- Check for exceptions being silently caught

```python
# Add debug prints
def on_button_click(self):
    print("Button clicked!")  # Debug
    self.do_something()

# Check signal connection
self.button.clicked.connect(self.on_button_click)
print(f"Connected: {self.button.receivers(self.button.clicked)}")
```

#### 4. Theme Not Loading

**Symptom:** Default Qt style instead of custom theme

**Debug:**
```python
# In main.py, add debug
def apply_theme(self):
    theme = config.get('theme', 'light')
    print(f"Loading theme: {theme}")

    style_path = os.path.join(...)
    print(f"Style path: {style_path}")
    print(f"Exists: {os.path.exists(style_path)}")

    if os.path.exists(style_path):
        with open(style_path, 'r') as f:
            content = f.read()
            print(f"Loaded {len(content)} characters")
            self.setStyleSheet(content)
```

#### 5. Notifications Not Showing

**Symptom:** No notifications appear

**Debug:**
```python
# Check setting
from src.config import config
print(f"Notifications enabled: {config.get('notifications_enabled')}")

# Test plyer directly
from plyer import notification
try:
    notification.notify(
        title="Test",
        message="Testing",
        timeout=5
    )
    print("Plyer notification sent")
except Exception as e:
    print(f"Plyer error: {e}")
```

### Logging

**Add logging to track issues:**

```python
# At top of file
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename='app.log'
)

logger = logging.getLogger(__name__)

# In code
logger.debug("Debug message")
logger.info("Info message")
logger.warning("Warning message")
logger.error("Error message")
logger.exception("Exception occurred")  # Includes traceback
```

### PyQt5 Debugging

**Enable Qt warnings:**

```python
# In main.py
import sys
from PyQt5.QtCore import qInstallMessageHandler, QtMsgType

def qt_message_handler(mode, context, message):
    if mode == QtMsgType.QtDebugMsg:
        print(f"Qt Debug: {message}")
    elif mode == QtMsgType.QtWarningMsg:
        print(f"Qt Warning: {message}")
    elif mode == QtMsgType.QtCriticalMsg:
        print(f"Qt Critical: {message}")
    elif mode == QtMsgType.QtFatalMsg:
        print(f"Qt Fatal: {message}")

qInstallMessageHandler(qt_message_handler)
```

## Building and Distribution

### Development Build

```bash
# Just run from source
python src/main.py
```

### Production Build (Executable)

**Basic build:**
```bash
pyinstaller --name="WorkHealthManager" --windowed --onefile src/main.py
```

**With icon and resources:**
```bash
pyinstaller ^
  --name="WorkHealthManager" ^
  --windowed ^
  --onefile ^
  --icon=resources/icons/app_icon.ico ^
  --add-data="resources/styles;resources/styles" ^
  src/main.py
```

**Build output:**
- `dist/WorkHealthManager.exe` - Standalone executable
- `build/` - Temporary build files (can delete)
- `WorkHealthManager.spec` - Build configuration

### Testing Executable

```bash
# Run built executable
cd dist
WorkHealthManager.exe

# Check for errors
# Should create database and config in %APPDATA%
```

### Common Build Issues

**Missing modules:**
```bash
# Add hidden imports to .spec file
hiddenimports=['plyer.platforms.win.notification']
```

**Missing files:**
```bash
# Add data files
--add-data="path/to/file;destination/path"
```

**Large file size:**
- Use `--onefile` for single executable
- Or use `--onedir` for folder with dependencies (faster startup)

## Version Control

### Git Workflow

**.gitignore includes:**
```
venv/
__pycache__/
*.pyc
*.pyo
*.db
*.log
build/
dist/
*.spec
.vscode/
.idea/
```

**Commit checklist:**
- [ ] Code works and tested
- [ ] No debug print statements
- [ ] No hardcoded paths
- [ ] Comments added for complex logic
- [ ] Updated relevant documentation

**Commit message format:**
```
[Type] Brief description

- Detailed change 1
- Detailed change 2

Related to #issue-number (if applicable)
```

**Types:**
- `[Feature]` - New feature
- `[Fix]` - Bug fix
- `[Refactor]` - Code refactoring
- `[Docs]` - Documentation only
- `[Style]` - Code style changes
- `[Test]` - Adding tests

## Performance Optimization

### Database Performance

**Use indexes:**
```python
class MyModel(BaseModel):
    # ...fields...

    class Meta:
        indexes = (
            (('field1', 'field2'), False),  # Composite index
        )
```

**Batch operations:**
```python
# Bad - N queries
for item in items:
    Todo.create(title=item)

# Good - 1 query
Todo.insert_many([{'title': item} for item in items]).execute()
```

**Select only needed fields:**
```python
# Bad - loads all fields
todos = Todo.select()

# Good - only title and priority
todos = Todo.select(Todo.title, Todo.priority)
```

### UI Performance

**Lazy loading:**
```python
# Load data only when tab is activated
def on_tab_changed(self, index):
    if index == 2:  # Statistics tab
        self.statistics_widget.load_data()
```

**Throttle updates:**
```python
# Don't update on every tick
self.update_counter = 0

def on_tick(self):
    self.update_counter += 1
    if self.update_counter % 5 == 0:  # Update every 5 ticks
        self.update_display()
```

**Use QTimer instead of loops:**
```python
# Bad - blocks UI
while running:
    self.update()
    time.sleep(1)

# Good - non-blocking
self.timer = QTimer()
self.timer.timeout.connect(self.update)
self.timer.start(1000)
```

## Code Quality

### Code Review Checklist

**Before committing:**
- [ ] No hardcoded values (use config)
- [ ] No TODO comments (track in issue tracker)
- [ ] Error handling in place
- [ ] Resources cleaned up (timers stopped, connections closed)
- [ ] No memory leaks (widgets properly destroyed)
- [ ] Consistent code style
- [ ] Comments for complex logic
- [ ] No debug print statements

### Style Guide

Follow PEP 8:
```python
# Good
def calculate_score(todos, focus_time):
    """Calculate productivity score."""
    score = todos * 5 + focus_time / 4
    return min(score, 100)

# Bad
def calc(t,f):
    s=t*5+f/4
    return min(s,100)
```

**Naming conventions:**
- Functions: `snake_case`
- Classes: `PascalCase`
- Constants: `UPPER_CASE`
- Private methods: `_leading_underscore`

## Quick Command Reference

```bash
# Activate venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Update dependencies
pip freeze > requirements.txt

# Run app
python src/main.py

# Run in background (Windows)
start /B python src/main.py

# Build executable
pyinstaller --windowed --onefile src/main.py

# Check Python version
python --version

# List installed packages
pip list

# Database location
echo %APPDATA%\WorkHealthManager\workhealth.db

# Open database
sqlite3 %APPDATA%\WorkHealthManager\workhealth.db

# Clear database (CAUTION: deletes all data)
del %APPDATA%\WorkHealthManager\workhealth.db
del %APPDATA%\WorkHealthManager\config.json
```

## Troubleshooting Resources

### Documentation
- PyQt5: https://www.riverbankcomputing.com/static/Docs/PyQt5/
- Peewee: http://docs.peewee-orm.com/
- Python: https://docs.python.org/3/

### Common Error Messages

**"ModuleNotFoundError: No module named 'PyQt5'"**
→ Run: `pip install -r requirements.txt`

**"Database is locked"**
→ Close all app instances, delete lock file

**"Permission denied"**
→ Close app, run as administrator if needed

**"Failed to execute script"**
→ Missing dependencies in build, add to hiddenimports

## Getting Help

If stuck:
1. Check error message in console
2. Review relevant guide in `.claude/` directory
3. Search error message online
4. Check Qt/Peewee documentation
5. Review similar code in project
6. Add logging to track issue
