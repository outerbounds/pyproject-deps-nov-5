from metaflow import FlowSpec, step
from obproject import ProjectFlow

# @pypi_base(packages={"numpy": ">=2.3.4"})
class TestFlow(ProjectFlow):

    @step
    def start(self):
        import numpy as np

        self.n = np.array([1, 2, 3])
        self.next(self.end)

    @step
    def end(self):
        pass

if __name__ == "__main__":
    TestFlow()