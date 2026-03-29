from cffi import FFI
from os import path


def compile() -> None:
    """
    Compile Vulkan CFFI bindings.

    This function reads the Vulkan C definition file and compiles
    the CFFI bindings for the Vulkan API.
    """
    HERE = path.dirname(path.realpath(__file__))

    ffi = FFI()

    # read file
    with open(path.join(HERE, 'vulkan.cdef.h')) as f:
        cdef = f.read()

    # configure cffi
    ffi.cdef(cdef)
    ffi.set_source('vulkan._vulkancache', None)
    ffi.compile(verbose=True)


if __name__ == '__main__':
    compile()
    print('Vulkan CFFI bindings compiled successfully.')
