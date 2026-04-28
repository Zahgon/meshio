import meshio

from .._common import cell_data_from_raw, raw_from_cell_data, warn
from .._helpers import register_format
from ..xdmf.common import meshio_to_xdmf_type, xdmf_to_meshio_type


def read(filename):
    pass


def write_points_cells(filename, points, cells, **kwargs):
    pass


def write(filename, mesh, compression="gzip", compression_opts=4):
    pass


def _write_points(grid, points, compression, compression_opts):
    pass


def _write_cells(cell_blocks, grid, compression, compression_opts):
    pass


# In XDMF, the point/cell data are stored as
#
# <Attribute Name="phi" AttributeType="Scalar" Center="Node">
#   <DataItem DataType="Float" Dimensions="4" Format="HDF" Precision="8">
#     out.h5:/data2
#   </DataItem>
# </Attribute>
#
# We cannot register multiple entries with the same name in HDF, so instead of
# "Attribute", use
# ```
# NodeAttributes
#   -> name0 + data0
#   -> name1 + data0
#   -> ...
# CellAttributes
#   -> ...
# ```
# Alternative:
# ```
#  NodeAttribute0
#    -> name
#    -> data
#  NodeAttribute1
#    -> name
#    -> data
#  ...
# ```
# It's done similarly for Topologies (cells).
#
def _write_point_data(point_data, grid, compression, compression_opts):
    pass


def _write_cell_data(cell_data, grid, compression, compression_opts):
    pass


register_format(
    "hmf",
    [".hmf"],
    read,
    {"hmf": write},
)
