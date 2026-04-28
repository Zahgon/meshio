"""
I/O for the TetGen file format, c.f.
<https://wias-berlin.de/software/tetgen/fformats.node.html>
"""

import pathlib

import numpy as np

from ..__about__ import __version__
from .._common import warn
from .._exceptions import ReadError, WriteError
from .._helpers import register_format
from .._mesh import CellBlock, Mesh


def read(filename):
    pass


def write(filename, mesh, float_fmt=".16e"):
    pass


register_format("tetgen", [".ele", ".node"], read, {"tetgen": write})
