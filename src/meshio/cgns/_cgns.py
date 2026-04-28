"""
CGNS <https://cgns.github.io/>

TODO link to specification?
"""

import numpy as np

from .._exceptions import ReadError
from .._helpers import register_format
from .._mesh import Mesh


def read(filename):
    pass


def write(filename, mesh, compression="gzip", compression_opts=4):
    pass


register_format("cgns", [".cgns"], read, {"cgns": write})
