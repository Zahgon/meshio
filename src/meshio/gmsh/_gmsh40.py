"""
I/O for Gmsh's msh format (version 4.0, as used by Gmsh 4.1.5), cf.
<http://gmsh.info//doc/texinfo/gmsh.html#MSH-file-format-_0028version-4_0029>.
"""

from __future__ import annotations

from functools import partial

import numpy as np

from .._common import cell_data_from_raw, num_nodes_per_cell, raw_from_cell_data
from .._exceptions import ReadError
from .._mesh import CellBlock, Mesh
from .common import (
    _fast_forward_to_end_block,
    _gmsh_to_meshio_order,
    _gmsh_to_meshio_type,
    _meshio_to_gmsh_order,
    _meshio_to_gmsh_type,
    _read_data,
    _read_physical_names,
    _write_data,
    _write_physical_names,
)

c_int = np.dtype("i")
c_long = np.dtype("l")
c_ulong = np.dtype("L")
c_double = np.dtype("d")


def read_buffer(f, is_ascii: bool, data_size) -> Mesh:
    # Initialize the optional data fields
    pass


def _read_entities(f, is_ascii: bool):
    pass


def _read_nodes(f, is_ascii):
    pass


def _read_elements(f, point_tags, physical_tags, is_ascii):
    pass


def _read_periodic(f, is_ascii):
    pass


def write(filename, mesh: Mesh, float_fmt: str = ".16e", binary: bool = True) -> None:
    """Writes msh files, cf.
    <http://gmsh.info//doc/texinfo/gmsh.html#MSH-ASCII-file-format>.
    """
    pass


def _write_nodes(fh, points: np.ndarray, float_fmt: str, binary: bool) -> None:
    pass


def _write_elements(fh, cell_blocks: list[CellBlock], binary: bool):
    # TODO respect binary
    # write elements
    pass


def _write_periodic(fh, periodic, float_fmt, binary):
    pass
