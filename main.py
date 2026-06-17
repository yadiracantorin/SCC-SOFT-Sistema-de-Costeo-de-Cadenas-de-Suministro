import webview
import os
import sys
import base64
import tkinter.filedialog as fd

def resource(rel):
    """Resuelve rutas dentro del .exe (PyInstaller) o en desarrollo."""
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, rel)
    return os.path.join(os.path.dirname(__file__), rel)

class API:
    def save_file(self, filename, b64data):
        """Abre diálogo 'Guardar como' y escribe el archivo."""
        path = fd.asksaveasfilename(
            initialfile=filename,
            defaultextension=os.path.splitext(filename)[1],
            filetypes=[("Archivo Excel", "*.xlsx"), ("Todos", "*.*")]
        )
        if not path:
            return None
        data = base64.b64decode(b64data)
        with open(path, 'wb') as f:
            f.write(data)
        return path

if __name__ == '__main__':
    html_path = resource('app/SCC_SOFT_v4.html')
    url = f'file:///{html_path.replace(os.sep, "/")}'
    api = API()
    window = webview.create_window(
        title='SCC-SOFT v4 | Supply Chain Costing',
        url=url,
        js_api=api,
        width=1280,
        height=820,
        min_size=(900, 600),
        resizable=True,
    )
    webview.start(debug=False)
