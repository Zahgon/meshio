"""
I/O for Medit's format/Gamma Mesh Format,
Latest official up-to-date documentation and a reference C implementation at
<https://github.com/LoicMarechal/libMeshb>
"""

import struct
from ctypes import c_double, c_float

import numpy as np

from .._common import _pick_first_int_data, warn
from .._exceptions import ReadError
from .._files import open_file
from .._helpers import register_format
from .._mesh import Mesh
from ._medit_internal import medit_codes


def read(filename):
    pass


def _produce_dtype(string_type, dim, itype, ftype):
    """
    convert a medit_code to a dtype appropriate for building a numpy array
    """
    pass


def read_binary_buffer(f):

    pass


def read_ascii_buffer(f):
    pass


def write(filename, mesh, float_fmt=".16e"):
    pass


def write_ascii_file(filename, mesh, float_fmt=".16e"):
    pass


def write_binary_file(f, mesh):
    pass


register_format("medit", [".mesh", ".meshb"], read, {"medit": write})
