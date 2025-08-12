class A:
    def __init__(self):
        print("in A init")
        
    def feature1(self):
        print("feature 1A working")
    def feature2(self):
        print("feature 2A working")

class C():
    def __init__(self):
        print("in C init")
    def feature1(self):
        print("feature 1C working")
    def feature2(self):
        print("feature 2C working")


class B(A):
    def __init__(self):
        C.__init__(self)
        print("in B init")
    def feature1(self):
        print("feature 1B working")
    def feature2(self):
        print("feature 2B working")

b1=B()
#b1.feature2()

