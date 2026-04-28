import pathlib

from .._exceptions import ReadError
from .._helpers import register_format
from . import _vtk_42, _vtk_51


def read(filename):
    pass


def read_buffer(f):
    # The first line specifies the version
    pass


def write(filename, mesh, fmt_version: str = "5.1", **kwargs):
    pass


register_format(
    "vtk",
    [".vtk"],
    read,
    {
        "vtk42": _vtk_42.write,
        "vtk51": _vtk_42.write,
        "vtk": _vtk_51.write,
    },
)
