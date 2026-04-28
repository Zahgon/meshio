"""
I/O for DOLFIN's XML format, cf.
<https://people.sc.fsu.edu/~jburkardt/data/dolfin_xml/dolfin_xml.html>.
"""

import os
import pathlib
import re
from xml.etree import ElementTree as ET

import numpy as np

from .._common import warn
from .._exceptions import ReadError, WriteError
from .._helpers import register_format
from .._mesh import Mesh


def _read_mesh(filename):
    pass


def _read_cell_data(filename):
    pass


def read(filename):
    pass


def _write_mesh(filename, points, cell_type, cells):
    pass


def _numpy_type_to_dolfin_type(dtype):
    pass


def _write_cell_data(filename, dim, cell_data):
    pass


def write(filename, mesh):
    pass


register_format("dolfin-xml", [".xml"], read, {"dolfin-xml": write})
