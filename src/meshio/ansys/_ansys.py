"""
I/O for Ansys's msh format.

<https://romeo.univ-reims.fr/documents/fluent/tgrid/ug/appb.pdf>
"""

import re

import numpy as np

from ..__about__ import __version__
from .._common import warn
from .._exceptions import ReadError, WriteError
from .._files import open_file
from .._helpers import register_format
from .._mesh import Mesh


def _skip_to(f, char):
    pass


def _skip_close(f, num_open_brackets):
    pass


def _read_points(f, line, first_point_index_overall, last_point_index):
    # If the line is self-contained, it is merely a declaration
    # of the total number of points.
    pass


def _read_cells(f, line):
    # If the line is self-contained, it is merely a declaration of the total number of
    # points.
    pass


def _read_faces(f, line):
    # faces
    # (13 (zone-id first-index last-index type element-type))

    # If the line is self-contained, it is merely a declaration of
    # the total number of points.
    pass


def read(filename):  # noqa: C901
    # Initialize the data optional data fields
    pass


def write(filename, mesh, binary=True):
    pass


register_format("ansys", [".msh"], read, {"ansys": write})
