from functools import reduce

import numpy as np

from ..__about__ import __version__
from .._common import info, join_strings, replace_space, warn
from .._exceptions import ReadError, WriteError
from .._files import open_file
from .._mesh import Mesh
from .._vtk_common import (
    Info,
    meshio_to_vtk_order,
    meshio_to_vtk_type,
    vtk_cells_from_data,
)

# VTK 5.1 data types
vtk_to_numpy_dtype_name = {
    "float": "float32",
    "double": "float64",
    "int": "int",
    "vtktypeint8": "int8",
    "vtktypeint16": "int16",
    "vtktypeint32": "int32",
    "vtktypeint64": "int64",
    "vtktypeuint8": "uint8",
    "vtktypeuint16": "uint16",
    "vtktypeuint32": "uint32",
    "vtktypeuint64": "uint64",
}
numpy_to_vtk_dtype = {v: k for k, v in vtk_to_numpy_dtype_name.items()}

# supported vtk dataset types
vtk_dataset_types = [
    "UNSTRUCTURED_GRID",
    "STRUCTURED_POINTS",
    "STRUCTURED_GRID",
    "RECTILINEAR_GRID",
]
# additional infos per dataset type
vtk_dataset_infos = {
    "UNSTRUCTURED_GRID": [],
    "STRUCTURED_POINTS": [
        "DIMENSIONS",
        "ORIGIN",
        "SPACING",
        "ASPECT_RATIO",  # alternative for SPACING in version 1.0 and 2.0
    ],
    "STRUCTURED_GRID": ["DIMENSIONS"],
    "RECTILINEAR_GRID": [
        "DIMENSIONS",
        "X_COORDINATES",
        "Y_COORDINATES",
        "Z_COORDINATES",
    ],
}

# all main sections in vtk
vtk_sections = [
    "METADATA",
    "DATASET",
    "POINTS",
    "CELLS",
    "CELL_TYPES",
    "POINT_DATA",
    "CELL_DATA",
    "LOOKUP_TABLE",
    "COLOR_SCALARS",
]


def read(filename):
    pass


def read_buffer(f):
    # initialize output data
    pass


def _read_section(f, info):
    pass


def _read_subsection(f, info):
    pass


def _check_mesh(info):
    pass


def _generate_cells(dim):
    pass


def _generate_points(axis):
    pass


def _read_coords(f, data_type, is_ascii, num_points):
    pass


def _read_points(f, data_type, is_ascii, num_points):
    pass


def _read_int_data(f, is_ascii, num_items, dtype):
    pass


def _read_cell_types(f, is_ascii, num_items):
    pass


def _read_scalar_field(f, num_data, split, is_ascii):
    pass


def _read_field(f, num_data, split, shape, is_ascii):
    pass


def _read_fields(f, num_fields, is_ascii):
    pass


def _skip_meta(f):
    # skip possible metadata
    # https://vtk.org/doc/nightly/html/IOLegacyInformationFormat.html
    pass


def _pad(array):
    pass


def write(filename, mesh, binary=True):
    pass


def _write_points(f, points, binary):
    pass


def _write_cells(f, cells, binary):
    pass


def _write_field_data(f, data, binary):
    pass
