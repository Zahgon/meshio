"""
I/O for FLAC3D format.
"""

from __future__ import annotations

import re
import struct
import time

import numpy as np

from ..__about__ import __version__ as version
from .._common import warn
from .._exceptions import ReadError
from .._files import open_file
from .._helpers import register_format
from .._mesh import Mesh

meshio_only = {
    "zone": {
        "tetra": "tetra",
        "tetra10": "tetra",
        "pyramid": "pyramid",
        "pyramid13": "pyramid",
        "wedge": "wedge",
        "wedge12": "wedge",
        "wedge15": "wedge",
        "wedge18": "wedge",
        "hexahedron": "hexahedron",
        "hexahedron20": "hexahedron",
        "hexahedron24": "hexahedron",
        "hexahedron27": "hexahedron",
    },
    "face": {
        "triangle": "triangle",
        "triangle6": "triangle",
        "triangle7": "triangle",
        "quad": "quad",
        "quad8": "quad",
        "quad9": "quad",
    },
}


numnodes_to_meshio_type = {
    "zone": {4: "tetra", 5: "pyramid", 6: "wedge", 8: "hexahedron"},
    "face": {3: "triangle", 4: "quad"},
}


meshio_to_flac3d_type = {
    "triangle": "T3",
    "quad": "Q4",
    "tetra": "T4",
    "pyramid": "P5",
    "wedge": "W6",
    "hexahedron": "B8",
}


flac3d_to_meshio_order = {
    "triangle": [0, 1, 2],
    "quad": [0, 1, 2, 3],
    "tetra": [0, 1, 2, 3],
    "pyramid": [0, 1, 4, 2, 3],
    "wedge": [0, 1, 3, 2, 4, 5],
    "hexahedron": [0, 1, 4, 2, 3, 6, 7, 5],
}


meshio_to_flac3d_order = {
    "triangle": [0, 1, 2],
    "quad": [0, 1, 2, 3],
    "tetra": [0, 1, 2, 3],
    "pyramid": [0, 1, 3, 4, 2],
    "wedge": [0, 1, 3, 2, 4, 5],
    "hexahedron": [0, 1, 3, 4, 2, 7, 5, 6],
}


meshio_to_flac3d_order_2 = {
    "tetra": [0, 2, 1, 3],
    "pyramid": [0, 3, 1, 4, 2],
    "wedge": [0, 2, 3, 1, 5, 4],
    "hexahedron": [0, 3, 1, 4, 2, 5, 7, 6],
}


flag_to_numdim = {
    "zone": 3,
    "face": 2,
}


def _merge(a: dict, b: dict) -> dict:
    pass


def read(filename):
    """Read FLAC3D f3grid grid file."""
    pass


def read_buffer(f, binary):
    """Read binary or ASCII file."""
    pass


def _read_point_ascii(buf_or_line):
    """Read point coordinates."""
    pass


def _read_point_binary(buf_or_line):
    """Read point coordinates."""
    pass


def _read_cell_ascii(buf_or_line, point_ids):
    """Read cell connectivity."""
    pass


def _read_cell_binary(buf_or_line, point_ids):
    """Read cell connectivity."""
    pass


def _read_cell_group_binary(buf_or_line):
    # Group name
    pass


def _read_cell_group_ascii(buf_or_line, line: str):
    # a group line read
    # ```
    # ZGROUP 'group five' SLOT 5
    # ```
    pass


def _update_cells(cells, cell, flag):
    """Update cell list."""
    pass


def split_f_z(mesh):
    # FLAC3D makes a difference between ZONES (3D-cells only) and FACES
    # (2D-cells only). Split cells into zcells and fcells, along with the cell
    # sets etc.
    pass


def write(filename, mesh: Mesh, float_fmt: str = ".16e", binary: bool = False):
    """Write FLAC3D f3grid grid file."""
    pass


def _write_points(f, points, binary, float_fmt=None):
    """Write points coordinates."""
    pass


def _write_cells(f, cells, flag: str, binary: bool, gid):
    """Write cells."""
    pass


def _write_groups(f, cells, materials, flag, binary) -> None:
    """Write groups."""
    pass


def _translate_zcells(points, cells):
    """Reorder meshio cells to FLAC3D zones.

    Four first points must form a right-handed coordinate system (outward
    normal vectors). Reorder corner points according to sign of scalar triple
    products.
    """
    pass


def _translate_fcells(cells):
    """Reorder meshio cells to FLAC3D faces."""
    pass


def _translate_groups(cells, cell_data, field_data, flag):
    """Convert meshio cell_data to FLAC3D groups."""
    pass


def _write_table(f, data, ncol: int = 20):
    """Write group data table."""
    pass


register_format("flac3d", [".f3grid"], read, {"flac3d": write})
