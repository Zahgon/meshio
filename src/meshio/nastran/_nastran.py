"""
I/O for Nastran bulk data.
"""

from __future__ import annotations

import numpy as np

from ..__about__ import __version__
from .._common import num_nodes_per_cell, warn
from .._exceptions import ReadError
from .._files import open_file
from .._helpers import register_format
from .._mesh import CellBlock, Mesh

nastran_to_meshio_type = {
    "CELAS1": "vertex",
    "CBEAM": "line",
    "CBUSH": "line",
    "CBUSH1D": "line",
    "CROD": "line",
    "CGAP": "line",
    "CBAR": "line",
    "CTRIAR": "triangle",
    "CTRIA3": "triangle",
    "CTRAX6": "triangle6",
    "CTRIAX6": "triangle6",
    "CTRIA6": "triangle6",
    "CQUADR": "quad",
    "CSHEAR": "quad",
    "CQUAD4": "quad",
    "CQUAD8": "quad8",
    "CQUAD9": "quad9",
    "CTETRA": "tetra",
    "CTETRA_": "tetra10",  # fictive
    "CPYRAM": "pyramid",
    "CPYRA": "pyramid",
    "CPYRA_": "pyramid13",  # fictive
    "CPENTA": "wedge",
    "CPENTA_": "wedge15",  # fictive
    "CHEXA": "hexahedron",
    "CHEXA_": "hexahedron20",  # fictive
}
nastran_solid_types = ["CTETRA", "CPYRA", "CPENTA", "CHEXA"]
meshio_to_nastran_type = {v: k for k, v in nastran_to_meshio_type.items()}


def read(filename):
    pass


def read_buffer(f):
    # Skip until BEGIN BULK
    pass


# There are two basic categories of input data formats in NX Nastran:
#
# - "Free" format data, in which the data fields are simply separated by
#   commas. This type of data is known as free field data.
#
# - "Fixed" format data, in which your data must be aligned in columns of
#   specific width. There are two subcategories of fixed format data that differ
#   based on the size of the fixed column width:
#
#     - Small field format, in which a single line of data is divided into 10
#       fields that can contain eight characters each.
#
#     - Large field format, in which a single line of input is expanded into
#       two lines The first and last fields on each line are eight columns wide,
#       while the intermediate fields are sixteen columns wide. The large field
#       format is useful when you need greater numerical accuracy.
#
# See: https://docs.plm.automation.siemens.com/data_services/resources/nxnastran/10/help/en_US/tdocExt/pdf/User.pdf


def write(filename, mesh, point_format="fixed-large", cell_format="fixed-small"):
    pass


def _float_rstrip(x, n=8):
    pass


def _float_to_nastran_string(value, length=16):
    """
    From
    <https://docs.plm.automation.siemens.com/data_services/resources/nxnastran/10/help/en_US/tdocExt/pdf/User.pdf>:

    Real numbers, including zero, must contain a decimal point. You can enter
    real numbers in a variety of formats. For example, the following are all
    acceptable versions of the real number, seven:
    ```
    7.0   .7E1  0.7+1
    .70+1 7.E+0 70.-1
    ```

    This methods converts a float value into the corresponding string. Choose
    the variant with `E` to make the file less ambigious when edited by a
    human. (`5.-1` looks like 4.0, not 5.0e-1 = 0.5.)

    Examples:
        1234.56789 --> "1.23456789E+3"
        -0.1234 --> "-1.234E-1"
        3.1415926535897932 --> "3.14159265359E+0"
    """
    pass
    # The following is the manual float conversion. Keep it around for a while in case
    # we still need it.

    # aux = length - 2
    # # sfmt = "{" + f":{length}s" + "}"
    # sfmt = "{" + ":s" + "}"
    # pv_fmt = "{" + f":{length}.{aux}e" + "}"

    # if value == 0.0:
    #     return sfmt.format("0.")

    # python_value = pv_fmt.format(value)  # -1.e-2
    # svalue, sexponent = python_value.strip().split("e")
    # exponent = int(sexponent)  # removes 0s

    # sign = "-" if abs(value) < 1.0 else "+"

    # # the exponent will be added later...
    # sexp2 = str(exponent).strip("-+")
    # value2 = float(svalue)

    # # the plus 1 is for the sign
    # len_sexp = len(sexp2) + 1
    # leftover = length - len_sexp
    # leftover = leftover - 3 if value < 0 else leftover - 2
    # fmt = "{" + f":1.{leftover:d}f" + "}"

    # svalue3 = fmt.format(value2)
    # svalue4 = svalue3.strip("0")
    # field = sfmt.format(svalue4 + sign + sexp2)
    # return field


def _nastran_string_to_float(string):
    pass


def _chunk_line(line: str) -> tuple[list[str], bool]:
    # remove terminal newline
    pass


def _convert_to_vtk_ordering(cell, nastran_type):
    pass


def _convert_to_nastran_ordering(cell, nastran_type):
    pass


register_format("nastran", [".bdf", ".fem", ".nas"], read, {"nastran": write})
