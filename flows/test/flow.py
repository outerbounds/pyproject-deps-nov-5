from metaflow import FlowSpec, step

class TestFlow(FlowSpec):

    # @pypi(packages={"numpy": ""})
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