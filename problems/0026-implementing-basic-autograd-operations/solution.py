class Value:
    def __init__(self, data, _children=(), _op=''):
        self.data = data
        self.grad = 0
        self._backward = lambda: None
        self._prev = set(_children)
        self._op = _op
    def __repr__(self):
        def fmt(x):
            return int(x) if float(x).is_integer() else round(x, 4)
        return f"Value(data={fmt(self.data)}, grad={fmt(self.grad)})"

    def __add__(self, other):
        if not isinstance(other,Value):
            other=Value(other)
        result=Value(self.data+other.data,(self,other),'+')
        def _backward():
            self.grad+=result.grad
            other.grad+=result.grad
        result._backward=_backward
        return result

    def __mul__(self, other):
        if not isinstance(other,Value):
            other=Value(other)
        result=Value(self.data*other.data,(self,other),'*')
        def _backward():
            self.grad+=result.grad*other.data
            other.grad+=result.grad*self.data
        result._backward=_backward
        return result

    def relu(self):
        if self.data<0:
            d=0
        else:
            d=self.data
        result=Value(d,(self,),'<')
        def _backward():
            if self.data<0:
                self.grad+=0
            else:
                self.grad+=result.grad
        result._backward=_backward
        return result

    def backward(self):
        tree=[]
        passed=set()
        def order(node):
            if node not in passed:
                passed.add(node)
                for backing in node._prev:
                    order(backing)
                tree.append(node)
        order(self)
        self.grad=1
        for var in reversed(tree):
            var._backward()              
        pass