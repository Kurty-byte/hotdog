import sys
# Import necessary PyQt6 modules for building the GUI
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QListWidget, QLineEdit, QPushButton, QMessageBox, QListWidgetItem, QInputDialog
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon
# Import requests for HTTP communication with backend API
from api.api_client import get_tasks, add_task, update_task, delete_task

class TodoApp(QWidget):
    """
    TodoApp is the main window for the To-Do List application.
    It provides a simple interface to add and delete tasks using PyQt6 widgets.
    """
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("To-Do List")
        self.setGeometry(100, 100, 300, 400)
        # self.setWindowIcon(QIcon("C:/Users/kurtv/Documents/3rd Year/ITSD 81 - Desktop Application Development/API_demo/frontend/logo/ToDo List Logo.png"))
        # self.setWindowIcon(QIcon("C:/Users/kurtv/Documents/3rd Year/ITSD 81 - Desktop Application Development/API_demo/frontend/logo/ToDo List Logo.png"))
        self.setWindowIcon(QIcon("C:/Users/kurtv/OneDrive/Documents/3rd Year/ITSD 81 - Desktop Application Development/django/API_demo/frontend/logo/ToDo List Logo.png"))

        self.layout = QVBoxLayout()

        self.todo_list = QListWidget()
        self.todo_list.itemChanged.connect(self.handle_item_changed)  # For marking as done
        self.layout.addWidget(self.todo_list)

        self.input_layout = QHBoxLayout()
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Enter a new task")
        self.input_layout.addWidget(self.task_input)

        self.add_button = QPushButton("Add")
        self.add_button.clicked.connect(self.add_task)
        self.input_layout.addWidget(self.add_button)

        self.edit_button = QPushButton("Edit")
        self.edit_button.clicked.connect(self.edit_task)
        self.input_layout.addWidget(self.edit_button)

        self.delete_button = QPushButton("Delete")
        self.delete_button.clicked.connect(self.delete_task)
        self.input_layout.addWidget(self.delete_button)

        self.layout.addLayout(self.input_layout)
        self.setLayout(self.layout)

        # Load tasks from backend API on startup
        self.load_tasks()

    def load_tasks(self) -> None:
        """
        Loads all tasks from the backend API and populates the list widget.
        Uses api_client for API communication.
        """
        self.todo_list.clear()
        try:
            tasks = get_tasks()
            for task in tasks:
                if not task.get("deleted", False):
                    item = QListWidgetItem(task["text"])
                    item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable | Qt.ItemFlag.ItemIsEditable)
                    item.setCheckState(Qt.CheckState.Checked if task["done"] else Qt.CheckState.Unchecked)
                    item.setData(Qt.ItemDataRole.UserRole, task["id"])
                    self.todo_list.addItem(item)
        except Exception as e:
            QMessageBox.critical(self, "API Error", f"Failed to load tasks: {e}")

    def add_task(self) -> None:
        """
        Adds a new task to the backend via API and updates the list.
        Uses api_client for API communication.
        """
        task_text = self.task_input.text().strip()
        if not task_text:
            QMessageBox.warning(self, "Input Error", "Task cannot be empty.")
            return
        try:
            add_task(task_text)
            self.task_input.clear()
            self.load_tasks()
        except Exception as e:
            QMessageBox.critical(self, "API Error", f"Failed to add task: {e}")

    def delete_task(self) -> None:
        """
        Deletes the selected task(s) via API (soft delete) and updates the list.
        Uses api_client for API communication.
        """
        selected_items = self.todo_list.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Selection Error", "No task selected.")
            return
        for item in selected_items:
            task_id = item.data(Qt.ItemDataRole.UserRole)
            try:
                delete_task(task_id)
            except Exception as e:
                QMessageBox.critical(self, "API Error", f"Failed to delete task: {e}")
        self.load_tasks()

    def edit_task(self) -> None:
        """
        Allows editing the selected task's text using an input dialog and updates via API.
        Uses api_client for API communication.
        """
        selected_items = self.todo_list.selectedItems()
        if not selected_items:
            QMessageBox.warning(self, "Selection Error", "No task selected.")
            return
        item = selected_items[0]
        current_text = item.text()
        task_id = item.data(Qt.ItemDataRole.UserRole)
        new_text, ok = QInputDialog.getText(self, "Edit Task", "Edit the selected task:", text=current_text)
        if ok and new_text.strip():
            try:
                update_task(task_id, new_text.strip(), item.checkState() == Qt.CheckState.Checked)
                self.load_tasks()
            except Exception as e:
                QMessageBox.critical(self, "API Error", f"Failed to edit task: {e}")
        elif ok:
            QMessageBox.warning(self, "Input Error", "Task cannot be empty.")

    def handle_item_changed(self, item: QListWidgetItem) -> None:
        """
        Handles marking a task as done (checked) or not done (unchecked) and updates via API.
        Uses api_client for API communication.
        Changes the appearance of the item when checked.
        """
        task_id = item.data(Qt.ItemDataRole.UserRole)
        if task_id is not None:
            try:
                update_task(task_id, item.text(), item.checkState() == Qt.CheckState.Checked)
            except Exception as e:
                QMessageBox.critical(self, "API Error", f"Failed to update task: {e}")
        # Update font appearance
        font = item.font()
        font.setStrikeOut(item.checkState() == Qt.CheckState.Checked)
        item.setFont(font)

if __name__ == "__main__":
    # Create the QApplication object, which manages application-wide resources
    app = QApplication(sys.argv)
    # Create an instance of the TodoApp window
    window = TodoApp()
    # Show the main window
    window.show()
    # Start the application's event loop (waits for user interaction)
    sys.exit(app.exec())