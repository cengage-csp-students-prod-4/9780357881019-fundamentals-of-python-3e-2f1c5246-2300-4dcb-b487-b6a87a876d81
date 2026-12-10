"""
program: texteditor.py
Author: Michael Guillen

A simple text editor gui. You can open a text file, edit it
in the text area, and save it back out. New clears everything
so you can start a fresh file.
"""

from breezypythongui import EasyFrame
import tkinter.filedialog


class TextEditor(EasyFrame):
    def __init__(self):
        EasyFrame.__init__(self, title="Text Editor")

        # filename field
        self.addLabel(text="File name", row=0, column=0)
        self.fileField = self.addTextField(
            text="",
            row=0,
            column=1,
            columnspan=2,
            sticky="EW"
        )

        # text area already comes with the scrollbars
        self.textArea = self.addTextArea(
            text="",
            row=1,
            column=0,
            columnspan=3,
            width=70,
            height=20
        )

        # buttons
        self.addButton(text="New", row=2, column=0, command=self.newFile)
        self.addButton(text="Open", row=2, column=1, command=self.openFile)
        self.addButton(text="Save", row=2, column=2, command=self.saveFile)

    def newFile(self):
        self.fileField.setText("")
        self.textArea.setText("")
        self.setTitle("Text Editor")

    def openFile(self):
        fType = [("Text files", "*.txt"), ("Python files", "*.py"),
                 ("All files", "*")]
        fName = tkinter.filedialog.askopenfilename(parent=self,
                                                   filetypes=fType)
        # user hit cancel
        if fName == "" or fName == ():
            return

        with open(fName, "r") as f:
            text = f.read()

        self.textArea.setText(text)
        self.fileField.setText(fName)
        self.setTitle(fName)

    def saveFile(self):
        fName = self.fileField.getText().strip()

        # no name yet so ask where to save it
        if fName == "":
            fName = tkinter.filedialog.asksaveasfilename(parent=self)
            if fName == "" or fName == ():
                return

        # getText tacks an extra newline on the end
        text = self.textArea.getText()
        if text.endswith("\n"):
            text = text[:-1]

        with open(fName, "w") as f:
            f.write(text)

        self.fileField.setText(fName)
        self.setTitle(fName)
        self.messageBox(title="Saved", message="File saved.")


def main():
    TextEditor().mainloop()


if __name__ == "__main__":
    main()
