# This entrypoint file can be used to run and test the project locally
import mean_var_std
from unittest import main

print(mean_var_std.calculate([0, 1, 2, 3, 4, 5, 6, 7, 8]))

# Run unit tests automatically
main(module='test_module', exit=False)
