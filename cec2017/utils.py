# cec2017.utils
# Author: Duncan Tilley
# Additional functions for graphing and benchmarking

def surface_plot(function, domain=(-100,100), points=30, dimension=2, ax=None):
    """
    Creates a surface plot of a function.

    Args:
        function (function): The objective function to be called at each point.
        domain (num, num): The inclusive (min, max) domain for each dimension.
        points (int): The number of points to collect on each dimension. A total
            of points^2 function evaluations will be performed.
        dimension (int): The dimension to pass to the function. If this is more
            than 2, the elements after the first 2 will simply be zero,
            providing a slice at x_3 = 0, ..., x_n = 0.
        ax (matplotlib axes): Optional axes to use (must have projection='3d').
            Note, if specified plt.show() will not be called.
    """
    pass

def time(function, domain=(-100,100), points=30):
    """
    Returns the time in seconds to calculate points^2 evaluations of the
    given function.

    function
        The objective function to be called at each point.
    domain
        The inclusive (min, max) domain for each dimension.
    points
        The number of points to collect on each dimension. A total of points^2
        function evaluations will be performed.
    """
    pass
