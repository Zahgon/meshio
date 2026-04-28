"""
I/O for the OFF surface format, cf.
<https://en.wikipedia.org/wiki/OFF_(file_format)>,
<http://www.geomview.org/docs/html/OFF.html>.
"""

import numpy as np

from .._common import warn
from .._exceptions import ReadError
from .._files import open_file
from .._helpers import register_format
from .._mesh import CellBlock, Mesh


def read(filename):
    pass


def read_buffer(f):
    # assert that the first line reads `OFF`
    pass


def write(filename, mesh):
    pass


register_format("off", [".off"], read, {"off": write})
