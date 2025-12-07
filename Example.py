# c4d pyside6

import sys
import c4d
import os
os.add_dll_directory("YOUR C4D INSTALL PATH/resource/modules/python/libs/python39.win64.framework/dlls")

c4d_py_path = r'YOUR CUSTOM PATH'
sys.path.append(c4d_py_path)

from PySide6 import QtWidgets, QtGui, QtCore


class C4DCubeCreator(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("C4D create cube")
        self.resize(300, 100)
        
        self.cube_btn = QtWidgets.QPushButton("click to create cube")
        self.cube_btn.clicked.connect(self.create_cube)
        
        layout = QtWidgets.QVBoxLayout()
        layout.addWidget(self.cube_btn, alignment=QtCore.Qt.AlignCenter)
        self.setLayout(layout)

    def create_cube(self):
        try:
            doc = c4d.documents.GetActiveDocument()
            
            doc.StartUndo()
            
            cube = c4d.BaseObject(c4d.Ocube)

            doc.InsertObject(cube)
            
            doc.AddUndo(c4d.UNDOTYPE_NEW, cube)
            
            doc.EndUndo()
            c4d.EventAdd()

            QtWidgets.QMessageBox.information(self, "success", "cube created!")
            
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "error", f"create failed: {str(e)}")


if __name__ == "__main__":
    app = QtWidgets.QApplication.instance()
    if not app:
        app = QtWidgets.QApplication(sys.argv)
    
    window = C4DCubeCreator()
    window.show()
    
    if not c4d.documents.GetActiveDocument():
        sys.exit(app.exec())
    