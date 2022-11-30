___


* `pip` is a **`Package Manager for Python`**. it is used to install packages from `Python Package Index(PyPI)` and other indexes


* `venv`, `virtualenv`, `pipenv` are the **`Environment Manager for Python`**.They are used to isolate the packages tha used in a project from other projects allowing us to mantain different version of a package in different projects.


* `poetry` is **`Package and Dependency Manager for Python`**. They are not only to install packages but they are also used to manage the dependency of those packages.

* `conda` according my view, it is a combination of all the above having **`Package, Dependecy and Environment Manager`** not only for Python but also other languages like - `R, Ruby, Lua, Scala, Java, Javascript, C/C++, FORTRON and etc`.



`Pip` is commonly used for simple project the packages are not dependent on `C/C++, FORTRON, etc.`, such as `pytorch, CPython, etc.`. They simple and eazy to use.

for `pip` on its own does not support **virtual environments**, instead they use packages like `venv, virtualenv, pipenv` that support virutal enivronment for `pip`.


___


`__getitem__, __setitem__, __delitem__, __contains__, __call__, __enter__, __exit__, __len__` methods are to be defined before using. These methods are called __`magin method`__ or __`dunder methods`__

___


The Core difference between `Dict` and `OrderedDict` is that `OrderedDict` preserves the order in which the keys were inserted. where as a regular dict don't track the order and when iterating it will give the values in a random order.


___


## Comparison of reading a file with 10000+ lines using generator and direct reading

My understandiing from running several tests are that.

1. `Generator's` are slightly slower than direct `simple function`. The difference in time is: [~0.05] seconds

2. But, on the contrary the `simple function` comsume more memory than `Generator's`. The difference in the memory is [~0.22] MB


___

### Python Functions are said to be `First Class Objects`.

| | | | |
|-|-|-|-|

> ___Ans.___ This means that functions may be stored in data structures, passed as arguments, or used in contril structure.

#### **Properties of `first class functions`:**
> * A `Function` can be `passed or returned` from a `different function`.
> * Storing `Functions as variables` is possible.
> * `Functions` can be stored in a data strutrue such as `Hash tables, lists, dictionary, etc.`
> * `Functions` are an instance of Object type [^1].


___


The Difference between normal `def function` and `lambda function` is simply nothing but simplicity.
In a normal `def functions` we can perform multiple `expressions, nested conditions/loops, printing, raising error's, importing libraries, calling sub functions/different functions and etc.` and only returns unless and until it is explicitly mentioned.

*Whereas*, a `lambda functions` are single-line functions that reruns an object by default. It also doesn't compulsorily hold a function name in the local namespace like a normal `def function`

The key advantage for `lambda functions` is that, it execution time is relativly faster for the same operation.

___

[^1]: An `object type` is a user-defined aggregated datatype that contains data structure's along with the functions and procedures needed to manipulate the data's.
