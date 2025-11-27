"""Todo list widget for task management."""

from datetime import datetime
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                             QListWidget, QListWidgetItem, QLabel, QLineEdit,
                             QTextEdit, QComboBox, QDateTimeEdit, QDialog,
                             QFormLayout, QCheckBox, QMessageBox, QButtonGroup,
                             QRadioButton)
from PyQt5.QtCore import Qt, QDateTime
from PyQt5.QtGui import QFont, QColor
from src.models.todo import Todo
from src.utils.constants import PRIORITY_HIGH, PRIORITY_MEDIUM, PRIORITY_LOW
from src.utils.constants import COLOR_HIGH_PRIORITY, COLOR_MEDIUM_PRIORITY, COLOR_LOW_PRIORITY, COLOR_COMPLETED


class TodoDialog(QDialog):
    """Dialog for adding/editing todos."""

    def __init__(self, parent=None, todo=None):
        super().__init__(parent)
        self.todo = todo
        self.setWindowTitle("Edit Todo" if todo else "Add Todo")
        self.setMinimumWidth(400)
        self.init_ui()

        if todo:
            self.load_todo()

    def init_ui(self):
        """Initialize the UI."""
        layout = QFormLayout(self)

        # Title
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Enter task title...")
        layout.addRow("Title:", self.title_input)

        # Description
        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("Enter description (optional)...")
        self.description_input.setMaximumHeight(100)
        layout.addRow("Description:", self.description_input)

        # Priority
        self.priority_combo = QComboBox()
        self.priority_combo.addItems([PRIORITY_HIGH, PRIORITY_MEDIUM, PRIORITY_LOW])
        self.priority_combo.setCurrentText(PRIORITY_MEDIUM)
        layout.addRow("Priority:", self.priority_combo)

        # Due date
        self.due_date_check = QCheckBox("Set due date")
        self.due_date_check.toggled.connect(self.toggle_due_date)
        layout.addRow("", self.due_date_check)

        self.due_date_input = QDateTimeEdit()
        self.due_date_input.setCalendarPopup(True)
        self.due_date_input.setDateTime(QDateTime.currentDateTime())
        self.due_date_input.setEnabled(False)
        layout.addRow("Due Date:", self.due_date_input)

        # Buttons
        button_layout = QHBoxLayout()
        button_layout.addStretch()

        save_btn = QPushButton("Save")
        save_btn.clicked.connect(self.save)
        button_layout.addWidget(save_btn)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)

        layout.addRow("", button_layout)

    def toggle_due_date(self, checked):
        """Toggle due date input."""
        self.due_date_input.setEnabled(checked)

    def load_todo(self):
        """Load todo data into form."""
        self.title_input.setText(self.todo.title)
        self.description_input.setPlainText(self.todo.description or "")
        self.priority_combo.setCurrentText(self.todo.priority)

        if self.todo.due_date:
            self.due_date_check.setChecked(True)
            self.due_date_input.setDateTime(QDateTime(self.todo.due_date))

    def save(self):
        """Save the todo."""
        title = self.title_input.text().strip()
        if not title:
            QMessageBox.warning(self, "Error", "Please enter a title!")
            return

        description = self.description_input.toPlainText().strip()
        priority = self.priority_combo.currentText()

        due_date = None
        if self.due_date_check.isChecked():
            due_date = self.due_date_input.dateTime().toPyDateTime()

        if self.todo:
            # Update existing todo
            self.todo.title = title
            self.todo.description = description
            self.todo.priority = priority
            self.todo.due_date = due_date
            self.todo.save()
        else:
            # Create new todo
            Todo.create(
                title=title,
                description=description,
                priority=priority,
                due_date=due_date
            )

        self.accept()


class TodoWidget(QWidget):
    """Todo list widget."""

    def __init__(self):
        super().__init__()
        self.init_ui()
        self.load_todos()

    def init_ui(self):
        """Initialize the UI."""
        layout = QVBoxLayout(self)

        # Header with filters
        header_layout = QHBoxLayout()

        header_layout.addWidget(QLabel("Filter:"))

        self.filter_buttons = QButtonGroup(self)
        self.filter_all = QRadioButton("All")
        self.filter_today = QRadioButton("Today")
        self.filter_week = QRadioButton("This Week")
        self.filter_completed = QRadioButton("Completed")

        self.filter_all.setChecked(True)
        self.filter_buttons.addButton(self.filter_all, 0)
        self.filter_buttons.addButton(self.filter_today, 1)
        self.filter_buttons.addButton(self.filter_week, 2)
        self.filter_buttons.addButton(self.filter_completed, 3)

        header_layout.addWidget(self.filter_all)
        header_layout.addWidget(self.filter_today)
        header_layout.addWidget(self.filter_week)
        header_layout.addWidget(self.filter_completed)
        header_layout.addStretch()

        self.filter_buttons.buttonClicked.connect(self.load_todos)

        layout.addLayout(header_layout)

        # Todo list
        self.todo_list = QListWidget()
        self.todo_list.itemDoubleClicked.connect(self.edit_todo)
        layout.addWidget(self.todo_list)

        # Buttons
        button_layout = QHBoxLayout()

        add_btn = QPushButton("Add Todo")
        add_btn.clicked.connect(self.add_todo)
        button_layout.addWidget(add_btn)

        edit_btn = QPushButton("Edit")
        edit_btn.clicked.connect(self.edit_todo)
        button_layout.addWidget(edit_btn)

        delete_btn = QPushButton("Delete")
        delete_btn.clicked.connect(self.delete_todo)
        button_layout.addWidget(delete_btn)

        toggle_btn = QPushButton("Toggle Complete")
        toggle_btn.clicked.connect(self.toggle_complete)
        button_layout.addWidget(toggle_btn)

        button_layout.addStretch()

        layout.addLayout(button_layout)

    def load_todos(self):
        """Load todos based on current filter."""
        self.todo_list.clear()

        filter_id = self.filter_buttons.checkedId()

        if filter_id == 0:  # All
            todos = Todo.get_active_todos()
        elif filter_id == 1:  # Today
            todos = Todo.get_today_todos()
        elif filter_id == 2:  # This Week
            from src.utils.helpers import is_this_week
            todos = [t for t in Todo.get_active_todos() if t.due_date and is_this_week(t.due_date)]
        elif filter_id == 3:  # Completed
            todos = Todo.get_completed_todos()
        else:
            todos = Todo.get_active_todos()

        for todo in todos:
            self.add_todo_item(todo)

    def add_todo_item(self, todo):
        """Add a todo item to the list."""
        item = QListWidgetItem()
        item.setData(Qt.UserRole, todo.id)

        # Format text
        title = todo.title
        if todo.completed:
            title = f"✓ {title}"

        # Add due date if exists
        if todo.due_date:
            due_date_str = todo.due_date.strftime("%Y-%m-%d %H:%M")
            title += f" (Due: {due_date_str})"

        item.setText(title)

        # Set color based on priority
        if todo.completed:
            color = QColor(COLOR_COMPLETED)
        elif todo.priority == PRIORITY_HIGH:
            color = QColor(COLOR_HIGH_PRIORITY)
        elif todo.priority == PRIORITY_MEDIUM:
            color = QColor(COLOR_MEDIUM_PRIORITY)
        else:
            color = QColor(COLOR_LOW_PRIORITY)

        item.setForeground(color)

        # Strike-through if completed
        if todo.completed:
            font = item.font()
            font.setStrikeOut(True)
            item.setFont(font)

        self.todo_list.addItem(item)

    def add_todo(self):
        """Add a new todo."""
        dialog = TodoDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_todos()

    def edit_todo(self):
        """Edit selected todo."""
        current_item = self.todo_list.currentItem()
        if not current_item:
            return

        todo_id = current_item.data(Qt.UserRole)
        todo = Todo.get_by_id(todo_id)

        dialog = TodoDialog(self, todo)
        if dialog.exec_() == QDialog.Accepted:
            self.load_todos()

    def delete_todo(self):
        """Delete selected todo."""
        current_item = self.todo_list.currentItem()
        if not current_item:
            return

        reply = QMessageBox.question(
            self,
            "Confirm Delete",
            "Are you sure you want to delete this todo?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            todo_id = current_item.data(Qt.UserRole)
            todo = Todo.get_by_id(todo_id)
            todo.delete_instance()
            self.load_todos()

    def toggle_complete(self):
        """Toggle completion status of selected todo."""
        current_item = self.todo_list.currentItem()
        if not current_item:
            return

        todo_id = current_item.data(Qt.UserRole)
        todo = Todo.get_by_id(todo_id)

        if todo.completed:
            todo.mark_incomplete()
        else:
            todo.mark_completed()

        self.load_todos()
