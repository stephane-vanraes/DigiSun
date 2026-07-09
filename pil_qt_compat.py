# !/usr/bin/env python
# -*-coding:utf-8-*-
"""
Compatibility shim providing PIL.ImageQt.ImageQt for PyQt5.

Pillow >= 10.0 only auto-detects PyQt6/PySide6 in PIL.ImageQt, so the
ImageQt class is unavailable when only PyQt5 is installed (as in this
project). This reimplements that class against PyQt5 directly, reusing
Pillow's own (Qt-independent) align8to32 helper for the pixel layout.
"""

from PIL import Image
from PIL.ImageQt import align8to32
from PyQt5.QtGui import QImage, qRgba


def _rgb(r, g, b, a=255):
    return qRgba(r, g, b, a) & 0xFFFFFFFF


def _to_qimage_args(im):
    data = None
    colortable = None

    if im.mode == "1":
        img_format = QImage.Format_Mono
    elif im.mode == "L":
        img_format = QImage.Format_Indexed8
        colortable = [_rgb(i, i, i) for i in range(256)]
    elif im.mode == "P":
        img_format = QImage.Format_Indexed8
        colortable = []
        palette = im.getpalette()
        for i in range(0, len(palette), 3):
            colortable.append(_rgb(*palette[i:i + 3]))
    elif im.mode == "RGB":
        im = im.convert("RGBA")
        data = im.tobytes("raw", "BGRA")
        img_format = QImage.Format_RGB32
    elif im.mode == "RGBA":
        data = im.tobytes("raw", "BGRA")
        img_format = QImage.Format_ARGB32
    else:
        raise ValueError("unsupported image mode %r" % im.mode)

    size = im.size
    raw_data = data or align8to32(im.tobytes(), size[0], im.mode)
    return {"data": raw_data, "size": size, "format": img_format, "colortable": colortable}


class ImageQt(QImage):
    def __init__(self, im):
        """
        A PIL image wrapper for PyQt5. Subclass of QImage.

        :param im: A PIL Image object.
        """
        im_data = _to_qimage_args(im)
        # must keep a reference, or Qt will crash!
        self.__data = im_data["data"]
        super(ImageQt, self).__init__(
            self.__data,
            im_data["size"][0],
            im_data["size"][1],
            im_data["format"],
        )
        if im_data["colortable"]:
            self.setColorTable(im_data["colortable"])
