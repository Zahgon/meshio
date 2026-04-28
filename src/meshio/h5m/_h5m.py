"""
I/O for h5m, cf.
<https://www.mcs.anl.gov/~fathom/moab-docs/html/h5mmain.html>.
"""

from datetime import datetime

import numpy as np

from .. import __about__
from .._common import warn
from .._helpers import register_format
from .._mesh import CellBlock, Mesh

# def _int_to_bool_list(num):
#     # From <https://stackoverflow.com/a/33608387/353337>.
#     bin_string = format(num, '04b')
#     return [x == '1' for x in bin_string[::-1]]


def read(filename):
    pass


def write(filename, mesh, add_global_ids=True, compression="gzip", compression_opts=4):
    pass


register_format("h5m", [".h5m"], read, {"h5m": write})
