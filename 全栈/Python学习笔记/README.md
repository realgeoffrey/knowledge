# Python学习笔记

## 目录
1. [核心软件](#核心软件)
1. [语法](#语法)
1. [数据类型](#数据类型)
1. [The Zen of Python（Python之禅）](#the-zen-of-pythonpython之禅)
1. [网络数据采集](#网络数据采集)

---
### 核心软件
1. [conda](https://github.com/conda/conda)

    conda 管环境和软件包，Python 解释器也能按项目选版本。每个项目单独建环境，激活后先用 conda 装依赖，缺的再用 pip 补。

    | 功能 | 命令 | 说明 |
    |------|------|------|
    | 系统信息 | `conda info`、`conda info --all` | 看配置文件位置、镜像源等 |
    | 创建 | `conda create -n env_name python=3.13` | 克隆已有环境用 `conda create -n env_name --clone old_env` |
    | 切换 | `conda activate env_name`、`conda deactivate` | 进入指定环境、退回上一次环境 |
    | 列出环境 | `conda env list` 或 `conda info --envs` | 看有哪些环境 |
    | 删除环境 | `conda remove -n env_name --all` | 先退出要删除的环境，核对名称再删 |
    | 查包 | `conda list`、`conda search numpy` | 看当前环境装了什么、有哪些版本可装 |
    | 装包 | `conda install numpy` | 指定版本系列用 `numpy=2.2` |
    | 先看变更 | `conda install numpy --dry-run` | 解析依赖、检查冲突，列出要增删或更新的包，不实际改包 |
    | 更新、卸载 | `conda update numpy`、`conda remove numpy` | 操作当前环境 |
    | 更新 conda | `conda update -n base conda` | 在 base 更新，`conda --version` 看版本 |
    | 导出、重建 | `conda env export > env.yml`、`conda env create -f env.yml` | 导出当前环境，再按文件创建 |
    | 清理缓存 | `conda clean` 加选项 | `-i` 索引，`-p` 未使用的包，`-t` 压缩包，`-l` 日志，`--all` 包含以上各项 |
    | 配置 | `conda config --show` 查看，`--add`、`--set`、`--remove` 修改 | e.g. `conda config --add channels conda-forge` 加频道，`conda config --set channel_priority strict` 设优先级 |

2. pip

    pip 装 Python 包。激活项目环境，缺 pip 就先 `conda install pip`。用 `python -m pip install 包名`，明确装到这个解释器对应的环境。

    混装后又要改 conda 依赖，建议从环境配置重建，再补 pip 依赖。

>[conda 环境管理指南](https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html#using-pip-in-an-environment) · [知乎：pip install 和conda install有什么区别吗？](https://www.zhihu.com/question/395145313)

### 语法
1. 单引号 `'` 和双引号 `"` 效果一样。逻辑行换行结束语句，一行里可用 `;` 分隔简单语句。
1. 注释每行加 `#`。三引号写多行字符串，放模块、类或函数体开头可作文档字符串。
1. 变量名区分大小写，如 `firstname` 和 `FirstName`。可用 Unicode 字母（含汉字）、下划线等，不能以数字开头或用保留关键字。习惯用小写和下划线，如 `first_name`。
1. 在函数里改外部变量，先看它在哪定义。

    - 只读模块级变量通常不用声明。函数里给同名变量赋值，默认就把它当局部变量，赋值前读取会报 `UnboundLocalError`。要改模块里的绑定，先写 `global 名称`。全局变量可加 `G_` 前缀区分，能用参数和返回值就少改全局。
    - 跟 JS 闭包一样，嵌套函数能访问外层函数的变量。要重新绑定，用 `nonlocal 名称` 找最近已绑定该名称的外层函数，找不到就报 `SyntaxError`。
    - `del x` 解除名称绑定，其他引用还在。`del items[i]` 删除容器里的项。

1. 从 JS 转过来，先记这几个运算符。

    | 要做什么 | Python |
    | --- | --- |
    | 边算边赋值 | `:=` 海象运算符，Python 3.8+ |
    | 比值、比对象 | `==`、`!=` 比值，`is`、`is not` 看是不是同一个对象。`[] == []` 为真，`[] is []` 为假 |
    | 非、或、且 | `not` 返回布尔值，`or`、`and` 短路求值，返回最后求值的操作数。`0 or 10` 得 `10`，只想给 `None` 兜底时写 `10 if x is None else x` |
    | 向下取整除法 | `//`，如 `-3 // 2` 得 `-2` |
    | 包含、不包含 | `in`、`not in` |
    | 收集额外参数 | `*args` 收成元组，`**kwargs` 收成字典 |

1. `if 条件:`、`elif 条件:`、`else:`，条件不用括号。`下限 <= x < 上限` 一次检查上下界，中间表达式只算一次。
1. `for item in 可迭代对象:` 逐项取。字典默认取键，`for key, value in 字典.items():` 同时取键和值。用不到的循环变量习惯写 `_`。
1. `for-else`

    `for` 正常迭代完毕时才执行 `else`，空序列也算。若 `break`、`return` 或未捕获的异常提前离开循环，就会跳过 `else`。[Python 官方教程](https://docs.python.org/zh-cn/3/tutorial/controlflow.html#else-clauses-on-loops)

    ```py
    def find_index(items, target):
        for index, item in enumerate(items):
            if item == target:
                break
        else:
            return None
        return index

    print(find_index(['a', 'b'], 'b'))  # 1
    print(find_index(['a', 'b'], 'c'))  # None
    print(find_index([], 'c'))          # None
    ```
1. `pass` 只占位。
1. 读推导式和三元表达式时，遇到 `for`、`if`、`else` 就断个句。

    ```py
    items = [i for i in range(1, 10)]   # [1, 2, 3, 4, 5, 6, 7, 8, 9]
    items = [i for i in range(1, 10) if i % 3 == 0 or i % 5 == 0] # [3, 5, 6, 9]
    items = [i ** 2 for i in range(1, 10) if i % 3 == 0 or i % 5 == 0] # [9, 25, 36, 81]
    # 运行顺序：for -> if -> 产出的i进行 i ** 2计算

    items = [str(i)+'是偶数' if i%2==0 else str(i)+'是奇数' for i in range(1, 10) if i % 3 == 0 or i % 5 == 0] # ['3是奇数', '5是奇数', '6是偶数', '9是奇数']
    # 运行顺序：for -> if -> 产出的i进行 三元运算

    prices = {
        'AAPL': 191.88,
        'GOOG': 1186.96,
        'IBM': 149.24,
        'ORCL': 48.44,
        'ACN': 166.89,
        'FB': 208.09,
        'SYMC': 21.29
    }
    # 用股票价格大于100元的股票构造一个新的字典
    prices2 = {key: value for key, value in prices.items() if value > 100}

    # 支持三元运算符表达式： 值1 if 条件表达式 else 值2
    num = 2
    a = '偶数' if num%2==0 else '奇数'
    b = f"{'偶数' if num%2==0 else '奇数'}"
    ```
1. `break`、`continue` 只管当前循环。
1. Python 用**缩进**分代码块。每进一层通常多 4 个空格，同一块要对齐。括号内的续行可以按排版对齐。
1. `match-case`（Python 3.10+，结构模式匹配）

    1. `case 1 | 2 | 3:` 匹配任一字面值；单独的普通名称会捕获并绑定被匹配的值。
    2. `case _:`默认匹配（通配符）
    3. `case [x, y]:` 匹配两个元素的序列，如列表或元组；字符串、`bytes` 和 `bytearray` 不参与序列模式匹配。
    4. `case {'key': value}:` 匹配含 `'key'` 的映射，把对应的值绑定给 `value`，允许有其他键。
    5. `case Point(x=0, y=y):` 匹配 `Point` 及其子类的实例，要求属性 `x` 等于 0，把属性 `y` 的值绑定给变量 `y`。这里不会调用构造器。
    6. `case int(n) if n > 0:` 先匹配并绑定 `n`，再检查守卫条件。条件不成立就接着看下一条 `case`。
1. [内置函数](https://docs.python.org/zh-cn/3/library/functions.html) 无需 `import`。内置函数名可以被赋值覆盖，关键字不行。`help('keywords')` 可查看关键字。

    1. `input(提示信息)` 读一行字符串。要算数先转类型。

        >e.g. `import math; print(float(input('请输入半径：')) * 2 * math.pi)`
    1. `print`

        1. `print(值或变量)`
        2. `print(变量 := 10)`既能输出又能赋值（~~`print(变量 = 10)`~~ 报错）
        3. `print(f'\033[样式;前景色;背景色m内容...\033[0m')`

            >1. 前景色：30（黑）、31（红）、32（绿）、33（黄）、34（蓝）等。
            >2. 背景色：40（黑）、41（红）、42（绿）等。
            >3. 样式：0（默认）、1（加粗）、4（下划线）。

    1. `type(变量名或值)`检查类型
    1. `range` 和切片都含起点、不含终点，步长不能是 0。

        | 写法 | 取到的数 |
        | --- | --- |
        | `range(101)` | 0 到 100 |
        | `range(1, 101)` | 1 到 100，即 `[1, 101)` |
        | `range(1, 101, 2)` | 1、3、…、99 |
        | `range(100, 0, -2)` | 100、98、…、2 |

    1. 其余按用途查。

        | 用途 | 写法 |
        | --- | --- |
        | 容器 | `len(x)` 取长度，`list(x)` 转列表，`dict()` 建字典 |
        | 类型与身份 | `id(x)` 取对象标识，`hash(x)` 遇到不可哈希对象会报错。`isinstance(x, 类型)` 也接受类型元组，`issubclass(类, 父类)` 判断继承 |
        | 文件 | `open(路径, mode='r', encoding=None)`。`r` 读，`w` 覆盖写，`a` 追加，`x` 创建且已存在就失败，`b` 二进制，`t` 文本（默认），`+` 读写 |
        | 配对、编号 | `zip(a, b)` 按位置配成元组，默认取到较短的一边为止。Python 3.10+ 可加 `strict=True`，迭代时发现长度不一就报 `ValueError`。`enumerate(xs, start=0)` 给出索引和值 |
        | 映射、过滤 | `map(f, xs)` 逐个调用 f，`filter(f, xs)` 留下满足条件的项，分别返回 map、filter 对象 |
        | 排序、统计 | `sorted(xs, key=None, reverse=False)` 返回新列表。`min`、`max`、`sum` 求最小、最大、总和。`any` 看有无真值，`all` 看是否全真 |
        | 取整 | `abs(x)` 取绝对值。`round(x, 小数位数)` 取最近值，内置数值恰好居中取偶，如 `round(2.5) == 2` |
        | 幂、商、余数 | `pow(a, b)` 即 `a ** b`。整数且指数非负、`m != 0` 时，`pow(a, b, m)` 高效算 `(a ** b) % m`。`divmod(a, b)` 返回商和余数的元组 |
        | 进制和字符 | `bin`、`oct`、`hex` 把整数转成二、八、十六进制字符串。`ord` 取单个字符的 Unicode 码点，`chr` 转回来 |
        | 看对象 | `repr(x)` 给出便于调试的字符串表示，不保证能据此重建对象。`vars(x)` 取 `__dict__`，没有就报 `TypeError`，如 `vars([])`。`dir(x)` 看属性名，也可能含继承的方法 |
        | 执行代码 | `eval`、`exec` 会执行字符串里的 Python 代码，别传不可信输入 |
1. 需要 `import` 才能使用的标准库模块

    `math`、`random`、`string`、`operator`、`functools`、`time`、`enum`、`json`、`csv`、`re`、`heapq`、`itertools`、`collections`、`threading`、`abc`、`gc`、`glob`、`os`、`concurrent`、`asyncio`、`decimal`

    例如 `from functools import reduce` 后可用 `reduce(函数, 可迭代对象, 初始值)` 累积计算。
1. `import` 写在哪儿，就在哪儿绑定名称。同名后导入的覆盖前面的。函数里导入通常是局部变量，`if`、`for` 不另开作用域。

    - `import math` 绑定 `math`，`import math as m` 只绑定 `m`。
    - `from math import factorial` 绑定 `factorial`，加 `as f` 只绑定 `f`。
    - 逗号分隔多个名字，如 `import a, b`、`import a as A, b as B`、`from a import x1, x2`、`from a import x1 as A1, x2 as A2`。
1. 异常处理`try`、`except`、`else`、`finally`、`raise`

    ```py
    file = None
    try:
        file = open('致橡树.txt', 'r', encoding='utf-8')
        print(file.read())
    except FileNotFoundError:
        print('无法打开指定的文件!')
    except LookupError:
        print('指定了未知的编码!')
    except UnicodeDecodeError as err:
        print(f'读取文件时解码错误! {err}')
    except Exception as err:
        print(f'其他异常: {err}')
    else:
        print('没有异常')
    finally:
        if file:
            file.close()

    # 单独试试主动抛异常，去掉下一行的注释
    # raise ValueError('手动抛出异常')
    ```

    `try` 正常执行到末尾才进 `else`。`else` 里抛出的异常不会再被前面的 `except` 捕获。离开时通常都会执行 `finally`。

    `BaseException` 是所有异常的基类，常规异常继承 `Exception`，如 `ValueError`、`TypeError`、`KeyError`、`IndexError`。捕获顺序从具体到一般，裸写 `except:` 连系统退出也会拦住。
1. `with`

    用 `with` 管理上下文。离开代码块时做什么，取决于对象的 `__exit__`。例如，文件会关闭，线程锁会释放。

    ```py
    with open('致橡树.txt', encoding='utf-8') as file:
        print(file.read())
    # 离开代码块后文件已关闭
    ```

    进入 `sqlite3` 的 `with conn:` 不会自动开启事务。退出时若有未结束的事务，正常退出就提交，异常传出就回滚。没有事务，或显式设置了 `autocommit=True`（Python 3.12+），它就不处理事务。连接仍然开着，想同时关闭连接，可在外面再套一层 `closing`。

    ```py
    import sqlite3
    from contextlib import closing

    with closing(sqlite3.connect(':memory:')) as conn:
        conn.execute('CREATE TABLE items (id INTEGER)')
        with conn:
            conn.execute('INSERT INTO items VALUES (1)')
        print(conn.execute('SELECT COUNT(*) FROM items').fetchone())  # (1,)
    # 到这里连接才关闭
    ```
1. 迭代器、生成器

    1. `iter(obj)` 从可迭代对象取迭代器。迭代器的 `__iter__()` 返回自身，`__next__()` 取下一项，取完抛 `StopIteration`。
    2. 普通 `def` 函数里用 `yield`，调用就得到生成器。它也是迭代器，要下一项时才算。生成器表达式 `(表达式 for 变量 in 可迭代对象 if 条件)` 也一样，省去一次建完整列表的内存。
    3. 想双向传值，先 `next()` 或 `send(None)` 启动。再 `send(值)`，暂停处的 `yield` 表达式就收到这个值。`throw(异常)` 抛入异常，`close()` 关闭。
1. 并发编程

    - 等 I/O 多，用 `threading` 多线程。启用 GIL 的 CPython 同一解释器内，同一时刻只有一个线程执行 Python 字节码。CPython 3.13 起可选自由线程构建。
    - CPU 密集型任务用 `multiprocessing` 多进程利用多核。
    - 并发 I/O 多，可用 `asyncio`，由事件循环调度协程。在协程里直接调 `time.sleep(1)`，同一事件循环里的其他任务也得等。换成 `await asyncio.sleep(1)` 就能让出执行机会。只有同步接口的阻塞 I/O 可用 `await asyncio.to_thread(函数, 参数)`（Python 3.9+）。

### 数据类型
1. 整型 `int`。Python 3 的整数精度只受可用内存限制。`0b100 == 4`、`0o100 == 64`、`0x100 == 256` 分别是二、八、十六进制。
1. 浮点型 `float`。`123.456 == 1.23456e2` 是科学记数法。常见实现用 IEEE 754 双精度，`0.1 + 0.2 != 0.3`。要按十进制算，可用 `from decimal import Decimal`。`Decimal('0.1')` 精确表示十进制的 0.1，`Decimal(0.1)` 会把浮点数的近似值带进来。运算仍要考虑精度和舍入。
1. 字符串型`str`

    单引号、双引号，`'''`或`"""`支持换行字符串（`\n`可以用回车换行表示）

    | 操作 | 方法 |
    | --- | --- |
    | 改大小写 | `upper()`、`lower()`、`capitalize()`、`title()`、`swapcase()` |
    | 去首尾空白 | `strip()`、`lstrip()`、`rstrip()` |
    | 拆、拼、替换 | `split(分隔符, maxsplit)`、`分隔符.join(可迭代对象)`、`replace(旧, 新, count)` |
    | 查找、计数 | `find`、`index`、`count` 都可传 `(子串, start, end)`。找不到时 `find` 返回 -1，`index` 抛异常 |
    | 判断 | `startswith(前缀)`、`endswith(后缀)`、`isalpha()`、`isdigit()`、`isalnum()`、`isspace()` |
    | 格式化、编码 | `format()` 格式化，`encode(encoding)` 转 bytes |

    1. 原始字符串以 `r` 或 `R` 开头。`r'\n'` 保留反斜杠和字母 n，长度为 2。反斜杠仍影响引号的匹配，所以结尾不能有奇数个连续的反斜杠。

        ```py
        print("Hello,\nworld")
        # Hello,
        # world

        print(r"Hello,\nworld")
        # Hello,\nworld

        print(r"""Hello,
        \nworld""")
        # Hello,
        #\nworld
        ```

        主要用于正则表达式。e.g. `import re; print(re.match(r'^[0-9a-zA-Z_]{6,20}$', input('请输入用户名: ')))`
    1. `str(对象)` 调用 `__str__` 生成字符串。格式化有三种常见写法。
        1. Python 3 仍支持 `'浮点数%f' % 变量1`、`'浮点数%.1f 整数%d 字符串%s' % (变量1, 变量2, 变量3)`。
        2. `str.format` 用占位符。Python 2.6、3.0 就能写 `'{0}'.format(x)` 或 `'{name}'.format(name=x)`。省掉编号写 `'{}'.format(x)`，要从 2.7、3.1 算起。
        3. Python 3.6+ 的 f-strings 可写 `f'{变量1} {变量2:.2f}'`。3.8+ 用 `f'{变量 = }'` 同时输出变量名和值。
        4. <details>

            <summary>格式化规则：<code>f'{变量 : 格式化规则}'</code></summary>

            | 格式代码| 作用 | 举例代码 | 输出 |
            | ------ | ------ | ------ | ------ |
            | `{变量}` | 绑定变量到输出中 | `age = 18; f'{age}'` | `18` |
            | `{变量:+}` | 正负号 | `num = -18; f'{num:+}'` | `-18` |
            | `{变量:.nf}` | 小数点后保留 n 位 | `price = 123.456; f'{price:.2f}'` | `123.46` |
            | `{变量:<n}` | 左对齐，宽度为 n | `age = 18; f'{age:<10}'` | `18        ` |
            | `{变量:>n}` | 右对齐，宽度为 n | `age = 18; f'{age:>10}'` | `        18` |
            | `{变量:^n}` | 居中对齐，宽度为 n | `age = 18; f'{age:^10}'` | `    18    ` |
            | `{变量:字符^n}` | 居中对齐（^、<、>同理），宽度为 n，用字符补齐 | `age = 18; f'{age:x^10}'` | `xxxx18xxxx` |
            | `{变量:d}` | 以整数输出 | `age = 18; f'{age:d}'` | `18` |
            | `{变量:x}` | 以16进制输出（小写） | `age = 18; f'{age:x}'` | `12` |
            | `{变量:X}` | 以16进制输出（大写） | `age = 18; f'{age:X}'` | `12` |
            | `{变量:b}` | 以2进制输出 | `age = 18; f'{age:b}'` | `10010` |
            | `{变量:e}` | 以科学记数法输出（小写 e） | `price = 123.456; f'{price:e}'` | `1.234560e+02` |
            | `{变量:E}` | 以科学记数法输出（大写 E） | `price = 123.456; f'{price:E}'` | `1.234560E+02` |
            | `{变量:,}` | 每三位数添加逗号分隔 | `price = 12345.67; f'{price:,}'` | `12,345.67` |
            | `{变量:%}` | 以百分数输出（乘100） | `rate = 0.1234; f'{rate:%}'` | `12.340000%` |
            | `{变量:.n%}` | 以百分数输出（乘100），保留n位小数 | `rate = 0.1234; f'{rate:.1%}'` | `12.3%` |
            | `{变量:#x}` | 以16进制输出（包括“0x”前缀） | `age = 18; f'{age:#x}'` | `0x12` |
            | `{变量:#o}` | 以8进制输出（包括“0o”前缀） | `age = 18; f'{age:#o}'` | `0o22` |
            | `{变量:#b}` | 以2进制输出（包括“0b”前缀） | `age = 18; f'{age:#b}'` | `0b10010` |

            可以互相组合使用。
            </details>
1. 布尔型 `bool` 是 `int` 的子类。`True == 1`、`False == 0`，类型仍不同。空容器、零、`None`、`False` 都是假值。自定义类型可用 `__bool__` 或 `__len__` 定义真值。
1. `None` 是 `NoneType` 唯一的值。函数没显式返回值就返回 `None`。赋值 `x = None` 后能读 `x`，直接读未定义的名称会报错。
1. 列表（list）用 `[值, ...]` 创建，**可以原地改**。支持正反向索引、切片、`in`、`not in`、`+` 拼接和 `*` 重复。比较时按顺序逐项比。

    - **推导式**　先筛出 1 到 99 中 3 或 5 的倍数，`items = [i for i in range(1, 100) if i % 3 == 0 or i % 5 == 0]`。再求平方，`items2 = [num ** 2 for num in items]`。多步处理用普通 `for` 更好读。
    - **重复的是引用**　`rows = [[]] * 3` 让三行共用一个列表，执行 `rows[0].append(1)` 后得到 `[[1], [1], [1]]`。各行要独立就写 `rows = [[] for _ in range(3)]`。
    - **增删**　`append(x)` 追加一项，`extend(xs)` 逐项追加，`insert(i, x)` 插入。`remove(x)` 删首个匹配项，`pop(i)` 删除并返回（默认最后一个），`clear()` 清空。
    - **查和排**　`index(x, start, end)` 找位置，`count(x)` 计数。`sort(key=None, reverse=False)` 和 `reverse()` 都改原列表并返回 `None`。要新的有序列表就用 `sorted(items)`。`copy()` 只浅拷贝外层列表。
1. 元组（tuple）**不能替换元素**，索引、切片、成员判断、拼接和重复跟列表类似。`()` 是空元组，`(1,)` 才是单元素元组，`(1)` 还是整数。打包再解包就能交换变量，`a, b = b, a`。
1. 集合（set`{值,}`）

    1. 集合是**可变**、无序的容器。用 `set()` 创建空集合，下例的打印顺序可能不同。
    2. 创建

        ><details>
        ><summary>e.g.</summary>
        >
        >```py
        >set1 = {1, 2, 3, 3, 3, 2}  # 至少一个元素，若无元素则是空字典：{}
        >print(set1)   # {1, 2, 3}
        >
        >set2 = {'banana', 'pitaya', 'apple', 'apple', 'banana', 'grape'}
        >print(set2)   # {'banana', 'pitaya', 'grape', 'apple'}
        >
        >set3 = set('hello')
        >print(set3)   # {'l', 'o', 'e', 'h'}
        >
        >set4 = set([1, 2, 2, 3, 3, 3, 2, 1])
        >print(set4)   # {1, 2, 3}
        >
        ># 生成式（推导式）创建
        >set5 = {num for num in range(1, 20) if num % 3 == 0 or num % 7 == 0}
        >print(set5)   # {3, 6, 7, 9, 12, 14, 15, 18}
        >```
        ></details>
    3. 集合中的元素必须可哈希（hashable）。

        可哈希对象的哈希值在其生命周期内保持不变，且相等对象的哈希值必须相同。列表和集合不可作为集合元素，`frozenset` 可以。元组只有在所有元素均可哈希时才可哈希。
    4. `in`、`not in`
    5. 交集（`&`、`set1.intersection(set2)`）、并集（`|`、`set1.union(set2)`）、差集（`-`、`set1.difference(set2)`）、对称差（`^`、`set1.symmetric_difference(set2)`）
    6. 比较运算：`==`、`!=`、`<`（真子集）、`<=`（`set1.issubset(set2)`）、`>`（真超集）、`>=`（`set1.issuperset(set2)`）

    - 不可变集合（frozenset、冻结集合）

        创建：`frozenset([1, 2, 3])`。frozenset是不可变类型，可以作为字典的键或集合的元素。

    >已有集合时，在 CPython 里查成员平均是 O(1)，查列表最坏要扫过全部元素。只查一次还得算上从列表建集合的成本。
1. 字典（dictionary`{键:值,}`）

    1. 字典是**可变**映射，Python 3.7+ 保证按插入顺序迭代。用 `{}`、`dict()`、`dict.fromkeys(键序列, 值)` 等创建。`dict.fromkeys('ab', [])` 的两个键共用一个列表，要各用各的就写 `{k: [] for k in 'ab'}`。
    2. 缺少键时，`get(键, 默认值)` 只返回默认值，`setdefault(键, 默认值)` 还会存进去。`pop(键, 默认值)` 删除并返回，`popitem()` 取出并删掉最后一对。`update(字典或键值对)` 更新，`clear()` 清空，`copy()` 浅拷贝。

        ><details>
        ><summary>e.g.</summary>
        >
        >```py
        >empty = {}     # 是 空字典；不是 空集合
        >
        >xinhua = {
        >  '麓': '山脚下',
        >  '路': '道，往来通行的地方；方面，地区：南～货，外～货；种类：他俩是一～人',
        >  '蕗': '甘草的别名',
        >  '潞': '潞水，水名，即今山西省的浊漳河；潞江，水名，即云南省的怒江'
        >}
        >print(xinhua)
        >
        >person = {
        >  'name': '王大锤',
        >  'age': 55,
        >  'height': 168,
        >  'weight': 60,
        >  'addr': '成都市武侯区科华北路62号1栋101',
        >  'tel': '13122334455',
        >  'emergence contact': '13800998877'
        >}
        >print(person)
        >
        ># dict函数(构造器)中的每一组参数就是字典中的一组键值对
        >person = dict(name='王大锤', age=55, height=168, weight=60, addr='成都市武侯区科华北路62号1栋101')
        >print(person)  # {'name': '王大锤', 'age': 55, 'height': 168, 'weight': 60, 'addr': '成都市武侯区科华北路62号1栋101'}
        >
        ># zip 按位置配对再建字典。第二例中多出的 6 到 9 会被忽略
        >items1 = dict(zip('ABCDE', '12345'))
        >print(items1)  # {'A': '1', 'B': '2', 'C': '3', 'D': '4', 'E': '5'}
        >items2 = dict(zip('ABCDE', range(1, 10)))
        >print(items2)  # {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5}
        >
        ># 用字典生成式（推导式）语法创建字典
        >items3 = {x: x ** 3 for x in range(1, 6)}
        >print(items3)  # {1: 1, 2: 8, 3: 27, 4: 64, 5: 125}
        >```
        ></details>
    3. 键和集合元素一样，必须**可哈希**。同一键后写覆盖先写。变量当键取的是值，如 `a = '某个值'`，`{a: 1}` 得 `{'某个值': 1}`。
    4. `keys()`、`values()`、`items()` 分别返回键、值、键值对视图，字典改了它们跟着变。键视图能做集合运算，值视图不能。值可哈希时，键值对视图也能做集合运算。
1. 函数`def`

    1. 位置参数按顺序传，关键字参数按名字传，顺序可换。

        ><details>
        ><summary>e.g.</summary>
        >
        >```py
        >def make_judgement(a, b, c):
        >    """判断三条边的长度能否构成三角形"""
        >    return a + b > c and b + c > a and a + c > b
        >
        ># 位置参数
        >print(make_judgement(1, 2, 3))         # False
        >
        ># 关键字参数
        >print(make_judgement(b=2, c=3, a=1))   # False
        >```
        ></details>

        1. `/` 前只能按位置传（positional-only arguments）。
        2. 单独的 `*` 后只能按 `参数名=值` 传。

        ><details>
        ><summary>e.g.</summary>
        >
        >```py
        ># `/`前面的参数是强制位置参数
        >def make_judgement(a, b, c, /):
        >    """判断三条边的长度能否构成三角形"""
        >    return a + b > c and b + c > a and a + c > b
        >make_judgement(b=2, c=3, a=1)  # TypeError: make_judgement() got some positional-only arguments passed as keyword arguments: 'a, b, c'
        >
        >
        ># `*`后面的参数是命名关键字参数
        >def make_judgement(*, a, b, c):
        >    """判断三条边的长度能否构成三角形"""
        >    return a + b > c and b + c > a and a + c > b
        >make_judgement(1, 2, 3)        # TypeError: make_judgement() takes 0 positional arguments but 3 were given
        >```
        ></details>
    1. 顺着下例读参数。`name` 必填，`age=18` 有默认值，`*scores` 把多出的位置参数收成元组，`country` 只能按名字传，最后 `**extra` 把多出的关键字参数收成字典。

        >默认值在定义函数时只算一次。写 `items=[]`，多次调用可能共用一个列表。想每次都拿新的，就默认 `None`，进函数再创建。

        ><details>
        ><summary>e.g.</summary>
        >
        >```py
        >def process_data(name, age=18, *scores, country="USA", **extra):
        >    print(f'{name=} {age=} {scores=} {country=} {extra=}')
        >
        >
        >process_data('geo',18,100,98,99,country='China',sex='male',level=1)   # => name='geo' age=18 scores=(100, 98, 99) country='China' extra={'sex': 'male', 'level':1}
        >```
        ></details>
    1. `def greet(name: str, prefix='Hi', times: int = 1) -> str:`

        类型标注给人、静态检查器和运行时工具看。Python 默认不据此检查参数和返回值。
    1. 函数可以赋给变量、当参数传、当结果返回，叫「一等函数」。接收或返回函数的叫「高阶函数」。
    1. 匿名函数 `lambda 参数1, 参数2: 表达式` 只能写一个表达式，算出来就是返回值。
    1. 装饰器

        `@decorator` 在定义函数时生效，相当于创建函数后执行 `func = decorator(func)`。任何可调用对象都能当装饰器，常见写法是接收原函数，返回能在调用前后加逻辑的包装函数。

        ><details>
        ><summary>e.g.</summary>
        >
        >```py
        >from functools import wraps
        >
        >def wrapper_func(func):
        >    @wraps(func)  # 保留原函数的名称、文档等信息
        >    def wrapper(*args, **kwargs):
        >        print(f'调用 {func.__name__}')
        >        return func(*args, **kwargs)
        >    return wrapper
        >
        >@wrapper_func
        >def real_func(props):
        >    print(props)
        >
        >real_func(1)  # 先打印「调用 real_func」，再打印 1
        >
        ># 上面带 @ 的函数定义可以展开成下面三行
        >def real_func(props):
        >    print(props)
        >real_func = wrapper_func(real_func)
        >```
        ></details>

        - 装饰器表达式从上往下求值，得到的装饰器再从下往上套。上层 `@a`、下层 `@b` 等价于 `func = a(b(func))`。
    1. 递归就是函数调用自己。超过深度限制通常抛 `RecursionError`，用 `sys.getrecursionlimit()` 看限制。
    1. 不含 `yield` 的 `async def` 定义协程函数。调用只得到协程对象，用 `await` 等它执行，或交给 `asyncio.create_task` 调度。普通脚本用 `asyncio.run(main())` 跑入口协程。含 `yield` 的 `async def` 定义异步生成器函数，调用后可用 `async for` 逐项取值。
1. 类`class`

    1. 用实例调普通方法时，Python 自动把实例传给第一个参数，习惯叫 `self`。`self` 和 `cls` 是约定，为了好读一般不改名。
    2. `__new__` 创建对象，`__init__` 初始化它。

    ```py
    class Student:
        school = '实验学校'  # 类属性
        def __init__(self, name, age):  # 初始化方法
            self.name = name
            self.age = age
        def study(self, course_name):
            print(f'{self.name}正在学习{course_name}.')


    stu1 = Student('ldh', 50)

    # 方案1. 通过“对象.方法”调用方法
    # .前面的对象就是接收消息的对象
    # 只需要传入第二个参数课程名称
    stu1.study('Python程序设计')             # => ldh正在学习Python程序设计.

    # 方案2. 通过“类.方法”调用方法（不推荐）
    # 第一个参数是接收消息的对象
    # 第二个参数是学习的课程名称
    Student.study(stu1, 'Python程序设计')    # => ldh正在学习Python程序设计.


    # 类的属性（方法）都可以直接通过类访问，不需要借助实例
    Student.school
    Student.__init__
    Student.study
    ```
    3. `_name` 约定为非公开。`Student` 类里的 `__name` 会改写成 `_Student__name`，减少跟子类重名的机会。类外用改写后的名字仍能访问。
    4. 可以用 `__slots__` 声明实例属性。实例没有 `__dict__` 时，给未声明的新属性赋值会引发 `AttributeError`。

        ><details>
        ><summary>e.g.</summary>
        >
        >```py
        >class Student:
        >    __slots__ = ('name', 'age')
        >
        >    def __init__(self, name, age):
        >        self.name = name
        >        self.age = age
        >
        >
        >stu = Student('王大锤', 20)
        >
        ># vars(stu) 会报 TypeError，这里的实例只有两个槽，没有 __dict__
        >stu.sex = '男'     # AttributeError: 'Student' object has no attribute 'sex'
        >```
        ></details>
    5. 类和实例都能调 `@staticmethod`、`@classmethod`。静态方法不自动传参，适合放在类里又用不到实例的函数。类方法自动接收所属类，习惯叫 `cls`。
    6. `@property` 让读取属性时执行方法。设置和删除分别用 `@属性名.setter`、`@属性名.deleter`。
    7. Python 支持多重继承，所有类都直接或间接继承 `object`。

        1. 子类可用 `super().__init__()` 接着初始化。
        2. 不同子类重写同一个方法，调用时各自执行自己的实现，这就是多态。

        ```py
        class Person:   # 默认 class Person(object)
            def __init__(self, name, age):
                self.name = name
                self.age = age
            def study(self, course_name):
                print(f'{self.name}随便学习{course_name}.')

        class Student(Person):  # class Student(父类1, 父类2,) 支持多重继承
            def __init__(self, name, age):
                super().__init__(name, age)     # 按照 MRO 顺序调用下一个类的初始化方法
            def study(self, course_name):       # 重写
                print(f'{self.name}正在努力学习{course_name}.')
        ```
        3. 多重继承时，`super().方法()` 沿 MRO（Method Resolution Order，方法解析顺序）找下一个实现。实例方法和 `__init__` 都一样。

            ```
              A
             / \
            B   C
             \ /
              D

            查看D类的MRO：`D.__mro__  # D → B → C → A → object`
            ```
            - Python 用 C3 算法给菱形继承等情况排出 MRO。继承关系无法满足单调性时会报错。

                ```py
                class A: pass
                class B(A): pass
                class C(A, B): pass  # TypeError: Cannot create a consistent method resolution


                class A: pass
                class B: pass
                class C(A, B): pass
                class D(B, A): pass
                class E(C, D): pass  # TypeError: Cannot create a consistent method resolution
                ```
    8. 抽象类、抽象方法（需要子类继承父类、重写方法）

        >面向对象三大支柱：封装、继承、多态。

        ```py
        from abc import ABCMeta, abstractmethod

        class Employee(metaclass=ABCMeta):  # 定义抽象基类（该类不能实例化）
            def __init__(self, name):
                self.name = name

            @abstractmethod                 # 具体子类须实现此方法才能实例化，重写时也可调用基类的实现
            def get_salary(self):
                """要求子类必须实现薪资计算方法"""
                pass                        # 什么也不做，也可以用`...`

        class Manager(Employee):
            def get_salary(self):
                return 15000.0

        class Programmer(Employee):
            def __init__(self, name, working_hour=0):
                self.working_hour = working_hour
                super().__init__(name)

            def get_salary(self):
                return 200.0 * self.working_hour
        ```
    - 枚举

        ```py
        from enum import Enum

        class Color(Enum):
            RED = 1
            GREEN = 2
            BLUE = 3


        print(Color.RED)        # => Color.RED
        print(Color.RED.name)   # => 'RED'
        print(Color.RED.value)  # => 1
        ```
    9. 元类

        类创建实例，元类创建类。看下面的 `B`，`type(B)` 是 `A`，`B.__bases__` 却是 `(object,)`。前者问「这个类是谁创建的」，后者问「它直接继承谁」。

        ```py
        class A(type):          # 元类（继承自type）
            pass

        class B(metaclass=A):   # 指定自定义元类（设置metaclass值）
            pass
        ```
    10. 常用魔术方法

        | 操作 | 调用的方法 |
        | --- | --- |
        | 初始化、终结 | `__init__`、`__del__`。`del x` 只解除绑定，别指望它立即调用 `__del__`。文件等资源用 `with` 管 |
        | 给用户、开发者看 | `__str__`、`__repr__` |
        | 长度、按索引读写删 | `__len__`、`__getitem__`、`__setitem__`、`__delitem__` |
        | 迭代、像函数一样调用 | `__iter__`、`__next__` 和 `__call__` |
        | 加减、比较 | `__add__`、`__sub__` 和 `__eq__`、`__lt__` 等 |
        | 哈希、真值 | `__hash__`、`__bool__` |
        | 进入、退出上下文 | `__enter__`、`__exit__` |

- **解包**　可迭代对象都能解包。`first, *rest = range(3)` 得 `first = 0`、`rest = [1, 2]`。`*` 收下剩余项，零项也会得到列表。字典直接解包取键。
- **切片**　`list`、`str`、`tuple`、`bytes`、`bytearray`、`range` 支持正反向索引和 `[start:end:stride]`。默认步长 1，省略的起止位置看方向，`[::-1]` 反转。列表和字节数组还能切片赋值。
- **变量换了对象，还是对象本身变了？** 对象存续期间 `id()` 固定。函数形参也绑定到传进来的对象。函数里 `items = []` 只换掉局部绑定，`items.append(1)` 改原列表，调用方也看得到。

    | 对比 | 不可变（Immutable） | 可变（Mutable） |
    | --- | --- | --- |
    | 类型 | `int`、`float`、`complex`、`str`、`tuple`、`frozenset`、`bool`、`bytes`、`NoneType` | `list`、`dict`、`set`、`bytearray`、常见自定义对象 |
    | 适用 | 固定数据，可共享读。元组不能替换元素，否则报 `TypeError`，但里面的列表仍可改 | 频繁原地修改。多线程对共享状态做复合读写要协调 |
    | 能当字典键吗？ | 看能否哈希。字符串能，含列表的元组不能 | 列表、字典、集合不能。默认按身份比较的自定义类实例通常能 |

    参考 [Python 数据模型](https://docs.python.org/zh-cn/3/reference/datamodel.html#objects-values-and-types) 和 [Python 编程常见问题](https://docs.python.org/zh-cn/3/faq/programming.html#how-do-i-write-a-function-with-output-parameters-call-by-reference)。

### [The Zen of Python（Python之禅）](https://peps.python.org/pep-0020/)
1. Beautiful is better than ugly. （优美比丑陋好）
2. Explicit is better than implicit.（显式比隐式好）
3. Simple is better than complex.（简单比复杂好）
4. Complex is better than complicated.（复杂比错综复杂好）
5. Flat is better than nested.（扁平比嵌套好）
6. Sparse is better than dense.（稀疏比密集好）
7. Readability counts.（可读性很重要）
8. Special cases aren't special enough to break the rules.（特殊情况也不应该违反这些规则）
9. Although practicality beats purity.（不过实用性优先于纯粹性）
10. Errors should never pass silently.（异常不应该被静默处理）
11. Unless explicitly silenced.（除非显式地让它静默）
12. In the face of ambiguity, refuse the temptation to guess.（遇到模棱两可的地方，不要胡乱猜测）
13. There should be one-- and preferably only one --obvious way to do it.（应当有一种显而易见的做法，最好只有一种）
14. Although that way may not be obvious at first unless you're Dutch.（不过一开始，这个做法也许没那么显而易见，除非你是荷兰人。这里拿荷兰人 Guido 开了个玩笑）
15. Now is better than never.（现在开始做比不做好）
16. Although never is often better than *right* now.（不过，永远不做往往又比非要马上做更好）
17. If the implementation is hard to explain, it's a bad idea.（如果一个实现很难解释清楚，这个主意就不好）
18. If the implementation is easy to explain, it may be a good idea.（如果一个实现很容易解释清楚，这或许是个好主意）
19. Namespaces are one honking great idea -- let's do more of those!（命名空间非常有用，我们应当多加利用）

### 网络数据采集
爬虫（crawler、spider）是按规则自动访问网页、提取信息的程序，常用于搜索引擎和数据采集。

1. **下载**　选种子页，用 User-Agent 标明身份，遵守网站条款。先读站点根目录的 `/robots.txt` 或有效缓存，核对目标路径。访问受限资源仍需授权。[RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html)
    - 首次取规则遇到网络故障或 HTTP 5xx，又没有可用缓存，就暂停抓取该站。
    - 允许后再下载，留出请求间隔。网络错误、超时等临时故障限次重试。遇 HTTP 429 降频，有 `Retry-After` 就按它指定的时间等。
2. **解析**　解码并处理编码错误，提取需要的信息。用 HTML 解析器取链接，相对地址转绝对地址。每个新链接都回到第 1 步，跨站要查新站点的规则。

    | 解析方式 | 对应的模块 | 速度 | 使用难度 |
    | --- | --- | --- | --- |
    | 正则提取（适合已定位的简单文本片段） | `re` | 取决于模式和输入 | 困难 |
    | XPath 解析 | `lxml` | 快 | 一般 |
    | CSS 选择器解析 | （第三方库） `bs4`或`pyquery` | 不确定 | 简单 |
3. **存储**　有用的数据去重后保存，后续增量更新。
4. **并发**　爬虫常在等 I/O，可用多线程或 `asyncio` + `aiohttp`。并发或分布式采集时，调度器分配线程或进程，后台监控任务和采集结果。
