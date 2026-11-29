"""
This module defines the AboutDialog class.
The class is a dialog that displays information about the application.
The AboutDialog class has the following methods:
    __init__: Initializes the dialog and its widgets.
    create_bold_label: Returns a label with bold text.
"""

__author__ = "Saad Nidae"
__version__ = "1.0.0"

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QDialog,
                               QDialogButtonBox,
                               QFormLayout,
                               QFrame,
                               QLabel,
                               QVBoxLayout)

class AboutDialog(QDialog):
    """Represents a dialog that displays information about the application."""

    def __init__(self, parent=None) -> None:
        """Initializes a new instance of the AboutDialog class.

        Args:
            parent: The window that owns the dialog.
        """

        super().__init__(parent)

        self.setWindowTitle("About Client Services")
        self.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)
        self.setFixedSize(380, 260)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 16)
        layout.setSpacing(12)

        title_label = QLabel("PiXELL-River Financial")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-size: 18pt; font-weight: bold;")
        layout.addWidget(title_label)

        subtitle_label = QLabel("Client Services")
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(subtitle_label)

        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setFrameShadow(QFrame.Shadow.Sunken)
        layout.addWidget(divider)

        details_layout = QFormLayout()
        details_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        details_layout.setVerticalSpacing(10)
        details_layout.addRow(self.__create_bold_label("Version:"), QLabel("1.0.0"))
        details_layout.addRow(self.__create_bold_label("Developer:"), QLabel("Saad Nidae"))
        details_layout.addRow(self.__create_bold_label("Email:"), QLabel("snidae@academic.rrc.ca"))
        details_layout.addRow(self.__create_bold_label("Course:"), QLabel("COMP-2327"))
        layout.addLayout(details_layout)

        layout.addStretch()

        button_box = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok)
        button_box.accepted.connect(self.accept)
        layout.addWidget(button_box)

    def __create_bold_label(self, text: str) -> QLabel:
        """Returns a label with bold text.

        Args:
            text: The text of the label.

        Returns:
            The label with the text in bold.
        """

        label = QLabel(text)
        label.setStyleSheet("font-weight: bold;")
        return label
    