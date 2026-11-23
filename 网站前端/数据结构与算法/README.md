# 数据结构与算法

## 目录
1. [数据结构（data structures）](#数据结构data-structures)

    1. [数组（array）](#数组array)
    1. [链表（linked list）](#链表linked-list)
    1. [栈（stack）](#栈stack)
    1. [队列（queue）](#队列queue)
    1. [散列表（hash、哈希表）](#散列表hash哈希表)
    1. [树（tree）](#树tree)

        1. [树的遍历](#树的遍历)
    1. [堆（heap）](#堆heap)

        1. [堆的创建](#堆的创建)
    1. [图（graph）](#图graph)
1. [算法（algorithms）](#算法algorithms)

    1. [算法效率评估（算法复杂度：时间、空间）](#算法效率评估算法复杂度时间空间)
    1. [分治（divide and conquer）](#分治divide-and-conquer)
    1. [回溯（backtracking）](#回溯backtracking)
    1. [动态规划（dynamic programming）](#动态规划dynamic-programming)
    1. [贪心（greedy）](#贪心greedy)
1. [排序算法](#排序算法)

    1. [评价维度](#评价维度)
    1. [比较排序](#比较排序)

        1. [插入排序（insertion sort）](#插入排序insertion-sort)
        1. [冒泡排序（bubble sort）](#冒泡排序bubble-sort)
        1. [快速排序（quick sort）](#快速排序quick-sort)
        1. [希尔排序](#希尔排序)
        1. [梳排序](#梳排序)
        1. [归并排序（merge sort）](#归并排序merge-sort)
        1. [选择排序（selection sort）](#选择排序selection-sort)
        1. [堆排序（heap sort）](#堆排序heap-sort)
    1. [非比较排序](#非比较排序)

        1. [桶排序（bucket sort）](#桶排序bucket-sort)
        1. [计数排序（counting sort）](#计数排序counting-sort)
        1. [基数排序（radix sort）](#基数排序radix-sort)
1. [搜索算法（查找算法）](#搜索算法查找算法)

    1. [二分搜索（binary search，二分查找）](#二分搜索binary-search二分查找)
    1. [暴力搜索](#暴力搜索)
    1. [哈希搜索](#哈希搜索)
    1. [树查找](#树查找)

---
>更详细的数据结构与算法：[javascript-algorithms](https://github.com/trekhleb/javascript-algorithms)。

## 数据结构（data structures）
数据结构是计算机中存储、组织数据的方式。同一组数据，组织方式不同，查找、插入和删除的代价也就不同。

1. `程序 = 数据结构 + 算法`：数据结构是为解决特定情况下的问题而设计的存储数据方式，算法是操作该数据结构的方法。
2. 选数据结构要看最常做什么操作。e.g. 频繁按下标取值，用数组方便。要在已知节点后反复插入，单链表只需改动几个指针。
3. **数组**、**链表** 是两种常见的基础结构。e.g. 栈和队列都可以用它们来实现。
4. 基本数据类型 与 数据结构 之间有什么联系与区别呢？

    同样一排数据，用数组存，靠下标找下一个。用链表存，顺着指针找下一个。**数据结构**讲的是数据怎么组织、怎么存，存数字还是字符都行。

    换句话说，基本数据类型提供了数据的“内容类型”，而数据结构提供了数据的“组织方式”。

### 数组（array）
这里先看定长数组。它用一块连续的空间存放等长元素，按下标就能算出元素的位置。若要在中间插入或删除元素，又要保持原有顺序，通常得移动后面的元素。

>JS 的普通 `Array` 长度可变，还可以有空位，语言本身没有规定它在内存里必须连续存放。

- 列表（list）

    列表是一串有先后顺序的元素，可以用链表实现，也可以用**动态数组**（dynamic array）实现。后者怎么做到长度可变呢？

    1. 初始容量：选取一个合理的数组初始容量。
    2. 数量记录：声明一个变量记录列表当前元素数量，并随着元素插入和删除实时更新。根据此变量，可以定位列表尾部，以及判断是否需要扩容。
    3. 扩容机制：数组满了，再申请一个更大的数组，把原来的元素依次搬过去。e.g. 每次容量翻倍，扩容那一次要搬 $O(n)$ 个元素，连续在末尾追加时，每次均摊 $O(1)$。

    - 副作用：预留的容量暂时用不上，会多占一部分空间。

>定长数组和单链表对比。下面按最坏情况算，数组插入时假设还有空位，链表插入、删除时假设已知前驱节点。若先按下标找前驱，链表还要花 $O(N)$ 时间。
>
>|              | 数组                  | 链表        |
>| ------------ | -------------------- | ---------- |
>| 存储方式     | 连续内存空间              | 无需连续     |
>| 数据结构长度  | 长度不可变               | 长度可变     |
>| 空间开销     | 缓存局部性通常较好         | 每个节点还要存指针 |
>| 优势操作     | 随机访问                 | 插入、删除   |
>| 按下标访问     | $O(1)$                 | $O(N)$     |
>| 保序插入     | $O(N)$                 | $O(1)$     |
>| 保序删除     | $O(N)$                 | $O(1)$     |

### 链表（linked list）
从头节点（head）出发，顺着指针一个个找。单链表的每个节点存数据和指向下一个节点的指针，尾节点指向 `null`。

>节点在内存中不必相邻，靠指针把它们串起来。
>
>1. 优点：可以按需申请节点，插入、删除时不必搬动后面的一串元素。
>2. 缺点：按下标访问时得从头走，每个节点还要占用额外的空间存指针。

<details>
<summary>TypeScript 定义：链表</summary>

以下示例分开看，栈和普通队列用的是第一个 `ListNode`。

```ts
/* 链表节点类 */
class ListNode {
    val: number;
    next: ListNode | null;
    constructor(val?: number, next?: ListNode | null) {
        this.val = val === undefined ? 0 : val;        // 节点值
        this.next = next === undefined ? null : next;  // 指向下一节点的引用
    }
}
```

```ts
/* 双向链表节点类 */
class ListNode {
    val: number;
    next: ListNode | null;
    prev: ListNode | null;
    constructor(val?: number, next?: ListNode | null, prev?: ListNode | null) {
        this.val = val  ===  undefined ? 0 : val;        // 节点值
        this.next = next  ===  undefined ? null : next;  // 指向后继节点的指针（引用）
        this.prev = prev  ===  undefined ? null : prev;  // 指向前驱节点的指针（引用）
    }
}
```
</details>

### 栈（stack）
后进先出（LIFO，Last In First Out）：仅允许在顶端进行插入数据、删除数据。

<details>
<summary>TypeScript 定义：栈</summary>

```ts
/* 基于链表实现的栈 */
class LinkedListStack {
    private stackPeek: ListNode | null; // 将头节点作为栈顶
    private stkSize: number = 0; // 栈的长度

    constructor() {
        this.stackPeek = null;
    }

    /* 获取栈的长度 */
    get size(): number {
        return this.stkSize;
    }

    /* 判断栈是否为空 */
    isEmpty(): boolean {
        return this.size == 0;
    }

    /* 入栈 */
    push(num: number): void {
        const node = new ListNode(num);
        node.next = this.stackPeek;
        this.stackPeek = node;
        this.stkSize++;
    }

    /* 出栈 */
    pop(): number {
        const num = this.peek();
        if (!this.stackPeek) throw new Error('栈为空');
        this.stackPeek = this.stackPeek.next;
        this.stkSize--;
        return num;
    }

    /* 访问栈顶元素 */
    peek(): number {
        if (!this.stackPeek) throw new Error('栈为空');
        return this.stackPeek.val;
    }

    /* 将链表转化为 Array 并返回 */
    toArray(): number[] {
        let node = this.stackPeek;
        const res = new Array<number>(this.size);
        for (let i = res.length - 1; i >= 0; i--) {
            res[i] = node!.val;
            node = node!.next;
        }
        return res;
    }
}
```

```ts
/* 基于数组实现的栈 */
class ArrayStack {
    private stack: number[];
    constructor() {
        this.stack = [];
    }

    /* 获取栈的长度 */
    get size(): number {
        return this.stack.length;
    }

    /* 判断栈是否为空 */
    empty(): boolean {
        return this.stack.length === 0;
    }

    /* 入栈 */
    push(num: number): void {
        this.stack.push(num);
    }

    /* 出栈 */
    pop(): number | undefined {
        if (this.empty()) throw new Error('栈为空');
        return this.stack.pop();
    }

    /* 访问栈顶元素 */
    top(): number | undefined {
        if (this.empty()) throw new Error('栈为空');
        return this.stack[this.stack.length - 1];
    }

    /* 返回 Array */
    toArray() {
        return this.stack.slice();
    }
}
```
</details>

### 队列（queue）
先进先出（FIFO，First In First Out）：仅允许在后端进行插入数据，在前端进行删除数据。

<details>
<summary>TypeScript 定义：队列</summary>

```ts
/* 基于链表实现的队列 */
class LinkedListQueue {
    private front: ListNode | null; // 头节点 front
    private rear: ListNode | null; // 尾节点 rear
    private queSize: number = 0;

    constructor() {
        this.front = null;
        this.rear = null;
    }

    /* 获取队列的长度 */
    get size(): number {
        return this.queSize;
    }

    /* 判断队列是否为空 */
    isEmpty(): boolean {
        return this.size === 0;
    }

    /* 入队 */
    push(num: number): void {
        // 尾节点后添加 num
        const node = new ListNode(num);
        // 如果队列为空，则令头、尾节点都指向该节点
        if (!this.front) {
            this.front = node;
            this.rear = node;
        } else {
            // 队列非空，将该节点添加到尾节点后
            this.rear!.next = node;
            this.rear = node;
        }
        this.queSize++;
    }

    /* 出队 */
    pop(): number {
        const num = this.peek();
        if (!this.front) throw new Error('队列为空');
        // 删除头节点
        this.front = this.front.next;
        if (!this.front) this.rear = null; // 最后一个节点出队
        this.queSize--;
        return num;
    }

    /* 访问队首元素 */
    peek(): number {
        if (this.size === 0) throw new Error('队列为空');
        return this.front!.val;
    }

    /* 将链表转化为 Array 并返回 */
    toArray(): number[] {
        let node = this.front;
        const res = new Array<number>(this.size);
        for (let i = 0; i < res.length; i++) {
            res[i] = node!.val;
            node = node!.next;
        }
        return res;
    }
}
```

```ts
/* 基于环形数组实现的队列 */
class ArrayQueue {
    private nums: number[]; // 用于存储队列元素的数组
    private front: number; // 队首指针，指向队首元素
    private queSize: number; // 队列长度

    constructor(capacity: number) {
        this.nums = new Array(capacity);
        this.front = this.queSize = 0;
    }

    /* 获取队列的容量 */
    get capacity(): number {
        return this.nums.length;
    }

    /* 获取队列的长度 */
    get size(): number {
        return this.queSize;
    }

    /* 判断队列是否为空 */
    empty(): boolean {
        return this.queSize == 0;
    }

    /* 入队 */
    push(num: number): void {
        if (this.size == this.capacity) {
            console.log('队列已满');
            return;
        }
        // 计算尾指针，指向队尾索引 + 1
        // 通过取余操作，实现 rear 越过数组尾部后回到头部
        const rear = (this.front + this.queSize) % this.capacity;
        // 将 num 添加至队尾
        this.nums[rear] = num;
        this.queSize++;
    }

    /* 出队 */
    pop(): number {
        const num = this.peek();
        // 队首指针向后移动一位，若越过尾部则返回到数组头部
        this.front = (this.front + 1) % this.capacity;
        this.queSize--;
        return num;
    }

    /* 访问队首元素 */
    peek(): number {
        if (this.empty()) throw new Error('队列为空');
        return this.nums[this.front];
    }

    /* 返回 Array */
    toArray(): number[] {
        // 仅转换有效长度范围内的列表元素
        const arr = new Array(this.size);
        for (let i = 0, j = this.front; i < this.size; i++, j++) {
            arr[i] = this.nums[j % this.capacity];
        }
        return arr;
    }
}
```
</details>

- 双向队列

    允许在头部和尾部执行元素的添加或删除操作。

    <details>
    <summary>TypeScript 定义：双向队列</summary>

    ```ts
    /* 双向链表节点 */
    class ListNode {
        prev: ListNode | null; // 前驱节点引用 (指针)
        next: ListNode | null; // 后继节点引用 (指针)
        val: number; // 节点值

        constructor(val: number) {
            this.val = val;
            this.next = null;
            this.prev = null;
        }
    }

    /* 基于双向链表实现的双向队列 */
    class LinkedListDeque {
        private front: ListNode | null; // 头节点 front
        private rear: ListNode | null; // 尾节点 rear
        private queSize: number; // 双向队列的长度

        constructor() {
            this.front = null;
            this.rear = null;
            this.queSize = 0;
        }

        /* 队尾入队操作 */
        pushLast(val: number): void {
            const node: ListNode = new ListNode(val);
            // 若链表为空，则令 front, rear 都指向 node
            if (!this.rear) {
                this.front = node;
                this.rear = node;
            } else {
                // 将 node 添加至链表尾部
                this.rear.next = node;
                node.prev = this.rear;
                this.rear = node; // 更新尾节点
            }
            this.queSize++;
        }

        /* 队首入队操作 */
        pushFirst(val: number): void {
            const node: ListNode = new ListNode(val);
            // 若链表为空，则令 front, rear 都指向 node
            if (!this.front) {
                this.front = node;
                this.rear = node;
            } else {
                // 将 node 添加至链表头部
                this.front.prev = node;
                node.next = this.front;
                this.front = node; // 更新头节点
            }
            this.queSize++;
        }

        /* 队尾出队操作 */
        popLast(): number | null {
            if (!this.rear) {
                return null;
            }
            const value: number = this.rear.val; // 存储尾节点值
            // 删除尾节点
            const temp = this.rear.prev;
            if (temp !== null) {
                temp.next = null;
                this.rear.prev = null;
            } else {
                this.front = null; // 删掉的是唯一的节点
            }
            this.rear = temp; // 更新尾节点
            this.queSize--;
            return value;
        }

        /* 队首出队操作 */
        popFirst(): number | null {
            if (!this.front) {
                return null;
            }
            const value: number = this.front.val; // 存储头节点值
            // 删除头节点
            const temp = this.front.next;
            if (temp !== null) {
                temp.prev = null;
                this.front.next = null;
            } else {
                this.rear = null; // 删掉的是唯一的节点
            }
            this.front = temp; // 更新头节点
            this.queSize--;
            return value;
        }

        /* 访问队尾元素 */
        peekLast(): number | null {
            return this.rear?.val ?? null;
        }

        /* 访问队首元素 */
        peekFirst(): number | null {
            return this.front?.val ?? null;
        }

        /* 获取双向队列的长度 */
        size(): number {
            return this.queSize;
        }

        /* 判断双向队列是否为空 */
        isEmpty(): boolean {
            return this.queSize === 0;
        }

        /* 打印双向队列 */
        print(): void {
            const arr: number[] = [];
            let temp = this.front;
            while (temp !== null) {
                arr.push(temp.val);
                temp = temp.next;
            }
            console.log('[' + arr.join(', ') + ']');
        }
    }
    ```

    ```ts
    /* 基于环形数组实现的双向队列 */
    class ArrayDeque {
        private nums: number[]; // 用于存储双向队列元素的数组
        private front: number; // 队首指针，指向队首元素
        private queSize: number; // 双向队列长度

        /* 构造方法 */
        constructor(capacity: number) {
            this.nums = new Array(capacity);
            this.front = 0;
            this.queSize = 0;
        }

        /* 获取双向队列的容量 */
        capacity(): number {
            return this.nums.length;
        }

        /* 获取双向队列的长度 */
        size(): number {
            return this.queSize;
        }

        /* 判断双向队列是否为空 */
        isEmpty(): boolean {
            return this.queSize === 0;
        }

        /* 计算环形数组索引 */
        index(i: number): number {
            // 通过取余操作实现数组首尾相连
            // 当 i 越过数组尾部后，回到头部
            // 当 i 越过数组头部后，回到尾部
            return (i + this.capacity()) % this.capacity();
        }

        /* 队首入队 */
        pushFirst(num: number): void {
            if (this.queSize === this.capacity()) {
                console.log('双向队列已满');
                return;
            }
            // 队首指针向左移动一位
            // 通过取余操作，实现 front 越过数组头部后回到尾部
            this.front = this.index(this.front - 1);
            // 将 num 添加至队首
            this.nums[this.front] = num;
            this.queSize++;
        }

        /* 队尾入队 */
        pushLast(num: number): void {
            if (this.queSize === this.capacity()) {
                console.log('双向队列已满');
                return;
            }
            // 计算尾指针，指向队尾索引 + 1
            const rear: number = this.index(this.front + this.queSize);
            // 将 num 添加至队尾
            this.nums[rear] = num;
            this.queSize++;
        }

        /* 队首出队 */
        popFirst(): number {
            const num: number = this.peekFirst();
            // 队首指针向后移动一位
            this.front = this.index(this.front + 1);
            this.queSize--;
            return num;
        }

        /* 队尾出队 */
        popLast(): number {
            const num: number = this.peekLast();
            this.queSize--;
            return num;
        }

        /* 访问队首元素 */
        peekFirst(): number {
            if (this.isEmpty()) throw new Error('The Deque Is Empty.');
            return this.nums[this.front];
        }

        /* 访问队尾元素 */
        peekLast(): number {
            if (this.isEmpty()) throw new Error('The Deque Is Empty.');
            // 计算尾元素索引
            const last = this.index(this.front + this.queSize - 1);
            return this.nums[last];
        }

        /* 返回数组用于打印 */
        toArray(): number[] {
            // 仅转换有效长度范围内的列表元素
            const res: number[] = [];
            for (let i = 0, j = this.front; i < this.queSize; i++, j++) {
                res[i] = this.nums[this.index(j)];
            }
            return res;
        }
    }
    ```
    </details>

### 散列表（hash、哈希表）
给一个键（key），先用哈希函数算出它落在哪个桶（bucket）里，再在桶里核对键，取出对应的值（value）。

>构建哈希表，用空间换时间。

- 两个不同的键落在同一个桶里，叫作哈希冲突。e.g. 用 `key % 100` 算下标，`1` 和 `101` 都落在 1 号桶。

    扩容、改进哈希函数可以减少冲突。遇到冲突，可以把同一个桶里的键值对串起来（链式地址），也可以按约定继续找别的空位（开放寻址）。下面用数组存放同一个桶里的键值对。

<details>
<summary>TypeScript 定义：散列表</summary>

```ts
/* 键值对 Number -> String */
class Pair {
  public key: number;
  public val: string;

  constructor(key: number, val: string) {
    this.key = key;
    this.val = val;
  }
}

/* 基于数组简易实现的哈希表 */
class ArrayHashMap {
  private readonly buckets: Pair[][];

  constructor() {
    // 初始化数组，包含 100 个桶
    this.buckets = Array.from({ length: 100 }, () => []); // 每个桶各用一个数组
  }

  /* 哈希函数 */
  private hashFunc(key: number): number {
    if (!Number.isSafeInteger(key)) throw new TypeError('本例只接受安全整数键');
    const n = this.buckets.length;
    return ((key % n) + n) % n; // 负数键也映射到 [0, n)
  }

  /* 查询操作 */
  public get(key: number): string | null {
    const bucket = this.buckets[this.hashFunc(key)];
    const pair = bucket.find(item => item.key === key);
    return pair?.val ?? null;
  }

  /* 添加操作 */
  public set(key: number, val: string) {
    const bucket = this.buckets[this.hashFunc(key)];
    const pair = bucket.find(item => item.key === key);
    if (pair) pair.val = val;
    else bucket.push(new Pair(key, val));
  }

  /* 删除操作 */
  public delete(key: number) {
    const bucket = this.buckets[this.hashFunc(key)];
    const index = bucket.findIndex(item => item.key === key);
    if (index !== -1) bucket.splice(index, 1);
  }

  /* 获取所有键值对 */
  public entries(): Pair[] {
    return this.buckets.flat();
  }

  /* 获取所有键 */
  public keys(): number[] {
    return this.entries().map(pair => pair.key);
  }

  /* 获取所有值 */
  public values(): string[] {
    return this.entries().map(pair => pair.val);
  }

  /* 打印哈希表 */
  public print() {
    let pairSet = this.entries();
    for (const pair of pairSet) {
      console.info(pair.key, '->', pair.val);
    }
  }
}

const table = new ArrayHashMap();
table.set(1, 'a');
table.set(101, 'b');
table.delete(1);
console.assert(table.get(1) === null && table.get(101) === 'b');
```
</details>

### 树（tree）
一种抽象数据类型，具有层次关系的集合。

- 具有以下的特点：

    1. 每个节点有零个或多个子节点。
    2. 没有父节点的节点称为根节点。
    3. 每一个非根节点有且只有一个父节点。
    4. 以同一节点的各个子节点为根，可以得到若干棵互不相交的子树。

>在树结构、链表结构等：节点 === 结点 === Node。

1. 二叉树（binary Tree）

    每个节点最多只有两个分支（即不存在分支度大于2的节点）的树结构。

    <details>
    <summary>TypeScript 定义：二叉树</summary>

    ```ts
    /* 二叉树节点类 */
    class TreeNode {
        val: number;
        left: TreeNode | null;
        right: TreeNode | null;

        constructor(val?: number, left?: TreeNode | null, right?: TreeNode | null) {
            this.val = val === undefined ? 0 : val; // 节点值
            this.left = left === undefined ? null : left; // 左子节点指针
            this.right = right === undefined ? null : right; // 右子节点指针
        }
    }
    ```
    </details>

    1. 满二叉树

        一棵二叉树只有度为0的结点和度为2的结点，并且度为0的结点在同一层上。h层（h从1开始）节点总数：`2^h - 1`；第h层节点数：`2^(h-1)`。
    2. 完全二叉树

        除了最底层节点可能没填满外，其余每层节点数都达到最大值，并且最下面一层的节点都集中在该层最左边的若干位置。最底层h层（h从1开始）节点数：`1` ~ `2^(h-1)`。

        ![complete-binary-tree.png](./images/complete-binary-tree.png)
    3. 二叉搜索树（Binary Search Tree，BST）

        >前面说的满、完全，指的是树的形状。二叉搜索树还规定了键的大小关系。这里先假设键不重复。

        1. 若它的左子树不空，则左子树上**所有**结点的值均小于它的根结点的值；
        2. 若它的右子树不空，则右子树上**所有**结点的值均大于它的根结点的值；
        3. 它的左、右子树也分别为二叉搜索树

        中序遍历得到递增序列。若允许重复键，还得约定相等时怎么存，遍历结果可以有相邻的相等项。

        ![binary-search-tree.png](./images/binary-search-tree.png)
    4. 平衡二叉搜索树（以 AVL 树为例，Adelson-Velsky and Landis）

        AVL 树要求每个节点的左右子树高度差的绝对值都不超过 1。红黑树也属于平衡二叉搜索树，有另一套平衡规则。

        ![balanced-binary-search-tree.png](./images/balanced-binary-search-tree.png)

2. B树（B-tree）

    >BST每个节点最多分2路，B树可以分几十上百路。同样多的数据，树更矮。从根走到叶，读的磁盘页通常更少，适合做索引、文件系统。

    一个结点长这样（示意：3 个关键字、4 棵子树；区间都是开的，父结点上的 `10`/`20`/`30` 本身就可命中，不必下钻）：

    ```
            [ 10 | 20 | 30 ]
           /    |    |    \
        <10  (10,20) (20,30)  >30
    ```

    1. 结点里多个关键字，**从小到大**排好；关键字把子树切成若干区间（和 BST「左小右大」同一思路，只是路更多）。
    2. 所有叶在同一层 → 天然平衡，不用像 AVL 那样靠旋转。
    3. 插入时，结点放不下就**分裂**，把中间关键字上提。删除后关键字太少，可以通过父结点向相邻兄弟借，借不到再**合并**。
    4. B树里：内部结点也可以存「真数据」。查到某个关键字，可能在半路就命中，不必一定走到叶。

3. B+树（B+ tree）

    >B树的变体。以 MySQL InnoDB 常用的聚簇索引、二级索引为例，记三个差别就够用。

    1. **索引记录存放在叶结点**。内部结点存分隔键和子结点指针，像「路标」一样指明往哪边走。
    2. 沿树找记录要走到叶结点。InnoDB 的聚簇索引叶结点存行数据，二级索引叶结点存索引列和主键值。如果还要读别的列，就得拿主键再去查聚簇索引（回表）。
    3. 叶结点之间用**链表**按顺序串起来 → `WHERE id BETWEEN a AND b` 这类范围查询：先定位到起点，再顺着链表扫，不必反复从根往下找。

    ```
    内部（路标；常见约定右子树最小键副本）:  [ 20 | 40 ]
                                              /    |    \
    叶（数据+链表）:                       [<20]→[20…40)→[≥40]→…
    ```

    | 对比 | B树 | B+树 |
    | --- | --- | --- |
    | 记录存在哪 | 内部或叶都可能有 | **只有叶** |
    | 范围查询 | 在树上中序走 | **叶链表**顺序扫 |
    | 内部结点 | 还要塞数据，能分的路相对少 | 只塞路标，同样一块磁盘能分更多路、树更矮 |
    | 常见用途 | 部分文件系统 | 关系库索引（等值 + 范围） |

    交互演示：<https://bplustree.app>

#### 树的遍历
树的遍历（树的搜索）：一种图的遍历，指的是按照某种规则，不重复地访问某种树的所有节点的过程。

1. 遍历

    1. 深度优先遍历（先往深走，遇到叶子节点再往回走）：

        >递归+栈，实现比较简单。

        1. 前（先）序遍历（pre-order traversal）：

            **根节点** -> 左子树 -> 右子树。
        2. 中序遍历（in-order traversal）：

            左子树 -> **根节点** -> 右子树。
        3. 后序遍历（post-order traversal）

            左子树 -> 右子树 -> **根节点**。
    2. 广度优先遍历（层级遍历）：

        >遍历+队列，实现比较简单。

        从上到下（从**根节点**到子树）、从左子树到右子树。
2. 搜索

    1. 深度优先搜索（depth-first search，DFS）沿一条分支尽量往深处找。以二叉树的先序遍历为例。

        1. 树非空时，将根节点放入**栈**中。
        2. 弹出栈顶节点，若找到目标，返回结果。
        3. 先压入右子节点，再压入左子节点，空节点跳过。栈后进先出，所以下次先检查左边。
        4. 重复步骤 2、3，直到找到目标或栈为空。栈空仍未找到，就返回「找不到目标」。
    2. 广度优先搜索（breadth-first search，BFS，宽度优先搜索，横向优先搜索）从根节点开始，逐层往下找。

        1. 树非空时，将根节点放入**队列**中。
        2. 取出队首节点，若找到目标，返回结果。
        3. 将它非空的子节点从左到右依次入队。
        4. 重复步骤 2、3，直到找到目标或队列为空。队列空仍未找到，就返回「找不到目标」。

    >二叉树有 $n$ 个节点、高度为 $h$ 层、最宽一层有 $w$ 个节点。两种搜索最坏都要访问 $n$ 个节点。上面的 DFS 栈最多占 $O(h)$ 空间，BFS 队列最多占 $O(w)$ 空间。

><details>
><summary>e.g.</summary>
>
>针对二叉树：
>
>```
>      1
>    /   \
>   2     3
>  / \     \
> 4   5     6
>    / \
>   7   8
>```
>
>1. 深度优先，先序遍历：
>
>    1  2  4  5  7  8  3  6
>2. 深度优先，中序遍历：
>
>    4  2  7  5  8  1  3  6
>3. 深度优先，后序遍历：
>
>    4  7  8  5  2  6  3  1
>4. 广度优先遍历（层级遍历）：
>
>    1  2  3  4  5  6  7  8
></details>

### 堆（heap）
这里说的是二叉堆，满足两个条件。

1. 是一棵完全二叉树。只有最底层的节点可能没填满，且从左往右依次填充。

    在数组起始位置为0的情形中：

    1. `父节点i`的左子节点在位置`2*i+1`
    2. `父节点i`的右子节点在位置`2*i+2`
    3. 非根节点 `i` 的父节点在位置`Math.floor((i-1)/2)`
2. 任意节点的值都小于等于（或大于等于）它的所有后裔，最小值（或最大值）在堆顶。兄弟节点之间没有大小要求。

    1. 小顶堆（min heap、最小堆、小根堆）：任意节点的值≤其子节点的值，根节点最小

        对下标从 0 开始的数组 `k`，只检查存在的子节点。若有左子节点，则 `k[i] <= k[2*i+1]`，若有右子节点，则 `k[i] <= k[2*i+2]`。
    2. 大顶堆（max heap、最大堆、大根堆）：任意节点的值≥其子节点的值，根节点最大

        同理，对每个存在的子节点，分别有 `k[i] >= k[2*i+1]`、`k[i] >= k[2*i+2]`。

#### 堆的创建
```js
// 创建大顶堆
function createMaxHeapify(arr) {
  arr = arr.slice(); // 浅复制

  /* 替换数组内位置 */
  function _swap(a, b) {
    var temp = arr[a];

    arr[a] = arr[b];
    arr[b] = temp;
  }

  /**
   * 左右子树已经是大顶堆。从当前节点往下调整，使它也不小于自己的子节点。
   * @param {Number} dadIndex 父节点索引
   * @param {Number} endIndex 调整到的最末尾索引
   */
  function _maxHeapify(dadIndex, endIndex) {
    var sonIndex = dadIndex * 2 + 1; // 父节点的左子节点位置

    if (sonIndex > endIndex) {
      /* 递归边界条件：子节点超出范围 */

      return;
    } else {
      if (sonIndex + 1 <= endIndex && arr[sonIndex] < arr[sonIndex + 1]) {
        /* 若有右子节点，选择两个子节点中较大的 */
        sonIndex += 1; // 父节点的右子节点位置
      }

      if (arr[dadIndex] < arr[sonIndex]) {
        _swap(dadIndex, sonIndex); // 保证父节点不小于子节点
        _maxHeapify(sonIndex, endIndex); // 原父节点下移后，继续调整这棵子树
      }
    }
  }

  var len = arr.length,
      i;

  // 将列表所有元素原封不动添加到堆中；倒序遍历堆（即层序遍历的倒序），依次对每个非叶节点执行“从顶至底堆化”
  for (i = Math.floor(len / 2) - 1; i >= 0; i--) {  /* i的初始值为堆的最后一个父节点（`Math.floor(len / 2) - 1 === Math.floor(len / 2 - 1)`） */
    _maxHeapify(i, len - 1);
  }

  return arr;
}
```

### 图（graph）
用顶点（vertex）表示对象，边（edge）表示对象之间的关系。e.g. 把城市看作顶点，单行道就是有向边，路程可以作为边的权重。

- 设有 $V$ 个顶点、$E$ 条边。邻接矩阵用 $O(V^2)$ 空间，查两点间有没有边只需 $O(1)$。邻接表用 $O(V+E)$ 空间，适合逐个找邻居。
- 用邻接表做 BFS 或 DFS，要标记访问过的顶点，避免绕圈。遍历整张图的时间复杂度是 $O(V+E)$。若从一个起点出发，只能走到可达的顶点，剩下的要另选起点。
- 无权图里，BFS 第一次到达某个顶点时，走过的边数最少。若边权不同，边数最少的路未必最短。

>其他数据结构：张量（Tensor），标量、向量、矩阵

---
## 算法（algorithms）
算法含义：[Hello 算法： 算法是什么](https://www.hello-algo.com/chapter_introduction/what_is_dsa/)

### 算法效率评估（算法复杂度：时间、空间）
1. 时间复杂度（Time Complexity）

    时间复杂度反映基本操作次数随输入规模增大的变化趋势。$O$ 给出的是渐进上界，比较时还要分清最好、平均和最坏情况。

    1. 设输入规模为 $n$，常见的增长速度从低到高排列如下。

        $O(1)$常数阶 < $O(log n)$对数阶 < $O(n)$线性阶 < $O(n * log n)$线性对数阶 < $O(n^2)$平方阶 < $O(n^3)$立方阶 < $O(2^n)$指数阶 < $O(n!)$阶乘阶
    2. <details>

        <summary>时间复杂度举例</summary>

        1. 二分搜索每次把范围减半，只搜索其中一半，本轮只做 $O(1)$ 的工作，时间复杂度为 $O(\log n)$。

            原因：[为什么说二分查找的时间复杂度是O(logn)](https://github.com/JasonGaoH/KnowledgeSummary/blob/master/docs/Algorithm/为什么说二分查找的时间复杂度是O(logn).md)。

            e.g. `function logRecur(n) { if (n <= 1) return 0; return logRecur(n / 2) + 1; }`
        2. 外层循环执行 $O(\log n)$ 次，每次内层都执行 $O(n)$ 次常数操作，总时间复杂度为 $O(n\log n)$。

            归并排序、堆排序的最坏时间复杂度，快速排序的平均时间复杂度，都属于这一类。
        3. 每层分出两个规模为 n-1 的子问题，且本层工作为 O(1) 的递归函数的时间复杂度： $O(2^n)$。

            e.g. `function expRecur(n) { if (n <= 1) return 1; return expRecur(n - 1) + expRecur(n - 1) + 1; }`
        4. 规模为 n 时递归调用 n 次，每次规模减少 1： $O(n!)$

            e.g. `function factorialRecur(n) { if (n == 0) return 1; let count = 0; for (let i = 0; i < n; i++) { count += factorialRecur(n - 1); } return count; }`
        </details>
2. 空间复杂度（Space Complexity）

    >看运行时需要多少内存，不看可执行文件有多大。

    空间复杂度反映占用空间的峰值如何随输入规模增长。算额外空间时，记得把递归调用栈也算进去。e.g. 上面的 `expRecur` 调用次数呈指数增长，但左右两次递归依次执行，栈深只有 $O(n)$。

### 分治（divide and conquer）
1. 通常基于递归实现，包括“分”和“治”两个步骤：

    1. 分（划分阶段）：递归地将原问题分解为两个或多个子问题，直至到达最小子问题时终止；
    2. 治（合并阶段）：从已知解的最小子问题开始，从底至顶地将子问题的解进行合并，从而构建出原问题的解。
2. 判断是否适合分治解决：

    1. 问题可以被**分解**：原问题可以被分解成规模更小、类似的子问题，以及能够以相同方式递归地进行划分；
    2. 子问题是**独立**的：子问题之间是没有交集的，互相没有依赖，可以被独立解决；
    3. 子问题的解可以被**合并**：原问题的解通过合并子问题的解得来。

- 分治一定更快吗？

    1. 得看划分、合并的开销和子问题的规模。e.g. 归并排序每层合并共花 $O(n)$，一共约 $\log_2 n$ 层。
    2. 互相独立的子问题还可以并行求解。

### 回溯（backtracking）
先选一个，接着往下试。走不通就撤销上一步，换一个再试。找到一个解就停，还是把所有解找完，看题目要求。

1. 搜索过程：

    通过深度优先搜索来尝试各种选择，当遇到不满足约束条件的情况时，则撤销上一步的选择，退回到之前的状态，并继续尝试其他选择。尝试与回退是两个方向相反的操作。

    1. 尝试
    2. 回退

### 动态规划（dynamic programming）
一个重要的算法范式，它将一个问题分解为一系列更小的子问题，并通过**存储子问题的解来避免重复计算**，从而大幅提升时间效率。

>递归树里，同一个子问题可能出现很多次。第一次算完就记下来，下次直接取，这叫记忆化搜索。

1. 以求最优解为例，通常关注以下几点。

    1. 重叠子问题
    2. 最优子结构

        原问题的最优解是从子问题的最优解构建得来的。
    3. 无后效性

        给定一个确定的状态，它的未来发展只与当前状态有关，而与当前状态过去所经历过的所有状态无关。
2. 求解步骤：

    1. 思考每轮的决策，定义状态，从而得到dp表；
    2. 找出最优子结构，进而推导出状态转移方程；
    3. 确定边界条件和状态转移顺序。

### 贪心（greedy）
一种常见的解决优化问题的算法，其基本思想是在问题的每个决策阶段，都选择当前看起来最优的选择，即贪心地做出局部最优的决策，以期望获得全局最优解。

1. 特性（保证找到最优解需要满足）：

    1. 贪心选择性质

        >对于许多问题，证明贪心选择性质不是一件易事。

        只有当局部最优选择始终可以导致全局最优解时，贪心算法才能保证得到最优解。
    2. 最优子结构

        原问题的最优解包含子问题的最优解。
2. 求解步骤：

    1. 问题分析

        梳理与理解问题特性，包括状态定义、优化目标和约束条件等。
    2. 贪心策略确定

        确定如何在每一步中做出贪心选择。这个策略能够在每一步减小问题的规模，并最终能解决整个问题。
    3. 正确性证明

        >先用小例子找反例。e.g. 硬币面值为 `1、3、4`，要凑 `6`，每次选能拿的最大面值会得到 `4+1+1`，实际 `3+3` 只要两枚。测试能帮我们排除错误策略，不能代替证明。

        通常需要证明问题具有贪心选择性质和最优子结构。这个步骤可能需要使用到数学证明，例如归纳法或反证法等。


>子问题侧重点：
>
>| 算法类型 | 子问题侧重点 |
>| --- | --- |
>| 分治算法 | 拆成几个独立的问题，分别算完再合起来。e.g. 归并排序。 |
>| 回溯算法 | 做一次选择，往下试，走不通就撤销。能提前排除的分支直接剪掉。 |
>| 动态规划 | 同一个子问题要算好几次，把结果存起来复用。e.g. 爬楼梯。 |
>| 贪心算法 | 每次选当前最优的，选定了就不回头。得能证明这样能得到整体最优解。 |

---
## 排序算法
>部分排序算法演示：[visualgo](https://visualgo.net/sorting)。

### 评价维度
1. [算法效率评估（算法复杂度：时间、空间）](#算法效率评估算法复杂度时间空间)
2. 稳定排序/非稳定排序：

    「稳定排序」在完成排序后，相等元素在数组中的相对顺序不发生改变。

    >e.g. 按成绩排序，小王和小李都是 90 分。若原来小王在前，稳定排序后小王仍然在前。
3. 比较排序/非比较排序：

    1. 「基于比较的排序」依赖于比较运算符（`<`、`=`、`>`）来判断元素的相对顺序，从而排序整个数组，对任意输入正确排序时，最坏情况下的比较次数下界为 $\Omega(n\log n)$。
    2. 「非比较排序」利用键的取值范围、数位等信息确定顺序。满足相应条件时，时间复杂度可达 $O(n)$。找最大值、最小值时仍可能用到比较运算。
4. 自适应排序/非自适应排序：

    「自适应排序」能利用输入中已有的顺序来减少工作量。

    1. e.g. 插入排序遇到已经有序的数组，只需逐个与前一项比较，时间复杂度为 $O(n)$。
    2. 本文的快速排序也有快有慢，但选首项作基准时，遇到有序数组恰好会退化。只看最好、最坏时间复杂度是否相同，判断不了自适应性。

怎么选排序？看数据量、内存、是否要稳定、数据是否已接近有序，再看算法对数据类型有没有要求。

![排序算法对比图](./images/sorting_algorithms_comparison.png)

---
### 比较排序
>下列空间复杂度区分排序过程和输入副本：示例开头的 `arr.slice()` 另占 O(n) 空间。

#### 插入排序（insertion sort）
```js
function insertionSort(arr) {
    arr = arr.slice();  // 浅复制

    var i, len, temp, j;

    for (i = 1, len = arr.length; i < len; i++) { /* 逐个取出与前面元素对比（前面元素已经排序） */
        temp = arr[i];   // 对比元素

        for (j = i - 1; j >= 0 && arr[j] > temp; j--) {   /* 向前逐个对比 */
            arr[j + 1] = arr[j];    // 若前面元素大于对比元素，则前面元素向后移一位
        }

        arr[j + 1] = temp;   // 对比元素插入空位
    }

    return arr;
}
```
>1. 思路：
>
>    - 顺序遍历元素（第一个元素默认已排序）：
>
>        - 取出对比元素，逐个遍历与前面排序元素对比：
>
>            若排序元素大于对比元素，将排序元素向后移一位；否则将对比元素插入到排序元素后一位。
>2. 稳定、比较排序
>3. 时间复杂度： $O(n^2)$（自适应排序）
>
>    元素互不相等且逆序时，要向后移动 `1 + 2 + ... + (n - 1)` 次，共 `n * (n - 1) / 2` 次。最好情况下数组已有序，只需 $O(n)$ 时间。
>4. 空间复杂度： $O(1)$（原地排序）

![插入排序图](./images/insertion-sort-1.gif)

#### 冒泡排序（bubble sort）
```js
function bubbleSort(arr) {
    arr = arr.slice();  // 浅复制

    var len = arr.length,
        i, j, temp, flag;

    for (i = 0; i < len - 1; i++) { /* 一共比较趟数 */
        flag = false; // 标志位：若某轮“冒泡”中没有执行任何交换操作，则说明数组已经完成排序，可直接返回结果

        for (j = 0; j < len - i - 1; j++) { /* 每一趟比较的次数（已置底的不需要比较） */
            if (arr[j] > arr[j + 1]) {    /* 相邻的元素大的放后面 */
                temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;

                flag = true;
            }
        }

        if (!flag) { break; }
    }

    return arr;
}
```
>1. 思路：
>
>    1. 比较相邻的元素：若第一个比第二个大，则交换它们两个；
>    2. 对每一对相邻元素作同样的比较，从开始第一对到结尾的最后一对。这步做完后，最后的元素会是最大的数；
>    3. 针对所有的元素重复以上的步骤，除了已经置底的（遍历几次就有几个元素置底）；
>    4. 持续每次对越来越少的元素重复上面的步骤，直到没有任何一对数字需要比较。
>2. 稳定、比较排序
>3. 时间复杂度： $O(n^2)$（自适应排序）
>
>    引入flag优化后，最好时间复杂度： $O(n)$。
>4. 空间复杂度： $O(1)$（原地排序）

![冒泡排序图](./images/bubble-sort-1.gif)

#### 快速排序（quick sort）
```js
function quickSort(arr) {
    arr = arr.slice();  // 浅复制

    var len = arr.length,
        i, middle, leftArr, rightArr;

    if (len <= 1) { /* 递归边界条件 */

        return arr;
    } else {
        for (i = 1, middle = arr[0], leftArr = [], rightArr = []; i < len; i++) {   /* 以0索引元素为「基准」 */
            if (arr[i] < middle) {   /* 小于基准的元素放左数组 */
                leftArr.push(arr[i]);
            } else {       /* 大于等于基准的元素放右数组 */
                rightArr.push(arr[i]);
            }
        }

        return quickSort(leftArr).concat([middle], quickSort(rightArr));   // 顺序合并左、中、右数组
    }
}
```
>1. 思路：
>
>    1. 从数列中挑出一个「基准」（pivot）元素；
>
>        >这里取第一项。若键互不相等，基准越接近中位数，划分就越均衡。若重复值很多，可以分成小于、等于、大于基准的三组，只递归处理两边。
>    2. 依次遍历其余元素，小于基准的放进左数组，大于或等于基准的放进右数组。
>    3. 递归地把前后两数组进行相同操作（分治策略：将一个较长数组的排序问题简化为两个较短数组的排序问题）。
>2. 常见的原地快速排序不稳定。本例顺序追加到左右数组，保留了相等元素的相对顺序。
>3. 时间复杂度：键互不相等、输入为随机排列时，平均 $O(n\log n)$。
>
>    本例遇到升序、降序或所有元素相等的数组时，每次只排好一个基准，左右两边分别有 0 和 $n-1$ 个元素（或相反）。比较次数为 `(n - 1) + (n - 2) + ... + 1`，最坏时间复杂度为 $O(n^2)$。
>4. 此实现为每层分配子数组：划分均衡时同时存活的数据占 O(n) 空间，极端不均衡时可达 O(n²)。若改用原地划分，额外空间主要来自递归栈，深度平均 O(log n)，最坏 O(n)。

![快速排序图](./images/quick-sort-1.gif)

#### 希尔排序
```js
function shellSort(arr) {
    arr = arr.slice();  // 浅复制

    var len = arr.length,
        gap, i, j, temp;

    for (gap = Math.floor(len / 2); gap > 0; gap = Math.floor(gap / 2)) {   /* 逐步缩小间隔，最后做一次间隔为 1 的插入排序 */
        for (i = gap; i < len; i++) {   /* 间隔为gap索引元素的插入排序 */
            temp = arr[i];

            for (j = i - gap; j >= 0 && arr[j] > temp; j -= gap) {
                arr[j + gap] = arr[j];
            }

            arr[j + gap] = temp;
        }
    }

    return arr;
}
```
>1. 思路：
>
>    将元素分为几个区域来提升*插入排序*的性能：让一个元素可以一次性朝最终位置前进一大步。算法再取越来越小的步长进行排序，最后是步长为1的插入排序。
>2. 非稳定、比较排序
>3. 时间复杂度：根据步长取值而变化，本例使用折半步长，每趟最好只需线性扫描，最好 $O(n\log n)$，最坏 $O(n^2)$
>4. 空间复杂度： $O(1)$

#### 梳排序
```js
function combSort(arr) {
    arr = arr.slice();  // 浅复制

    var SHRINK_FACTOR = 0.8,    // 递减率
        len = arr.length,
        gap, swapped, i, temp;

    for (gap = len, swapped = true; gap > 1 || swapped; ) {
        if (gap > 1) {
            gap = Math.floor(gap * SHRINK_FACTOR);  // 间距递减
        }

        swapped = false;

        for (i = 0; i < len - gap; i++) {
            if (arr[i] > arr[i + gap]) {
                temp = arr[i];
                arr[i] = arr[i + gap];
                arr[i + gap] = temp;

                swapped = true; // 进行过交换，因此还未排序好
            }
        }
    }

    return arr;
}
```
>1. 思路：
>
>    1. 改良自*冒泡排序*（仅比较相邻两项），比较的两项间距可以大于1；
>    2. 开始时的间距设定为数列长度，并在循环中以固定比率递减（0.8）；
>    3. 当间距递减为1时，进行冒泡排序。
>2. 非稳定、比较排序
>3. 时间复杂度： $O(n^2)$
>4. 空间复杂度： $O(1)$

![梳排序图](./images/comb-sort-1.gif)

#### 归并排序（merge sort）
```js
function mergeSort(arr) {
  arr = arr.slice(); // 浅复制

  var len = arr.length,
      midIndex, left, right;

  if (len <= 1) {
    /* 递归边界条件 */

    return arr;
  } else {
    midIndex = Math.floor(len / 2);
    left = arr.slice(0, midIndex);
    right = arr.slice(midIndex);

    return _merge(mergeSort(left), mergeSort(right));
  }
}

/* 合并2个已经分别排序好的数组 */
function _merge(arrA, arrB) {
  var newArr = [];
  var i = 0, j = 0;

  /* 两个游标只向前移动。键相等时先取左边，以保留原有顺序。 */
  while (i < arrA.length && j < arrB.length) {
    if (arrA[i] <= arrB[j]) {
      newArr.push(arrA[i++]);
    } else {
      newArr.push(arrB[j++]);
    }
  }

  return newArr.concat(arrA.slice(i), arrB.slice(j));
}
```
>1. 思路：
>
>    1. 从中间把数组分成两半，分别递归排序。长度为 0 或 1 时直接返回。
>    2. **归并**两个有序数组。每次取较小的那一项，相等时先取左边的。某一边取完，就把另一边剩下的接到末尾。
>2. 稳定、比较排序
>3. 时间复杂度： $O(n*log n)$（非自适应排序）
>4. 空间复杂度： $O(n)$（非原地排序）

![归并排序图](./images/merge-sort-1.gif)

#### 选择排序（selection sort）
```js
function selectionSort(arr) {
    arr = arr.slice();  // 浅复制

    var len = arr.length,
        i, j, minIndex, temp;

    for (i = 0; i < len - 1; i++) {
        minIndex = i;

        for (j = i + 1; j < len; j++) {  /* 找出最小的元素 */
            if (arr[minIndex] > arr[j]) {
                minIndex = j;
            }
        }

        temp = arr[minIndex];
        arr[minIndex] = arr[i];
        arr[i] = temp;
    }

    return arr;
}
```
>1. 思路：
>
>    从剩余未排序元素中寻找最小（大）元素，放到已排序数列的末尾。直到所有元素均排序完毕。
>2. 非稳定、比较排序
>3. 时间复杂度： $O(n^2)$（非自适应排序）
>4. 空间复杂度： $O(1)$（原地排序）

![选择排序图](./images/selection-sort-1.gif)

#### 堆排序（heap sort）
```js
function heapSort(arr) {
  arr = arr.slice(); // 浅复制

  /* 替换数组内位置 */
  function _swap(a, b) {
    var temp = arr[a];

    arr[a] = arr[b];
    arr[b] = temp;
  }

  /**
   * 左右子树已经是大顶堆。从当前节点往下调整，使它也不小于自己的子节点。
   * @param {Number} dadIndex 父节点索引
   * @param {Number} endIndex 调整到的最末尾索引
   */
  function _maxHeapify(dadIndex, endIndex) {
    var sonIndex = dadIndex * 2 + 1; // 父节点的左子节点位置

    if (sonIndex > endIndex) {
      /* 递归边界条件：子节点超出范围 */

      return;
    } else {
      if (sonIndex + 1 <= endIndex && arr[sonIndex] < arr[sonIndex + 1]) {
        /* 若有右子节点，选择两个子节点中较大的 */
        sonIndex += 1; // 父节点的右子节点位置
      }

      if (arr[dadIndex] < arr[sonIndex]) {
        _swap(dadIndex, sonIndex); // 保证父节点不小于子节点
        _maxHeapify(sonIndex, endIndex); // 原父节点下移后，继续调整这棵子树
      }
    }
  }

  var len = arr.length,
      i;

  // 将列表所有元素原封不动添加到堆中；倒序遍历堆（即层序遍历的倒序），依次对每个非叶节点执行“从顶至底堆化”
  for (i = Math.floor(len / 2) - 1; i >= 0; i--) {  /* i的初始值为堆的最后一个父节点（`Math.floor(len / 2) - 1 === Math.floor(len / 2 - 1)`） */
    _maxHeapify(i, len - 1);
  }

  for (i = len - 1; i > 0; i--) {
    /* 堆顶和当前堆尾交换，堆的大小减一，再从根节点向下调整 */
    _swap(0, i);
    _maxHeapify(0, i - 1);
  }

  return arr;
}
```
>1. 思路：
>
>    先花 $O(n)$ 时间自底向上创建[最大堆](#堆heap)。每一轮把堆顶的最大值换到堆尾，缩小堆的范围，只需从根节点向下调整，单轮最多花 $O(\log n)$ 时间。
>2. 非稳定、比较排序
>3. 时间复杂度： $O(n*log n)$（非自适应排序）
>4. 本例递归调整堆，占 O(log n) 栈空间；改用循环可将调整过程的额外空间降为 O(1)。

![堆排序图](./images/heap-sort-1.gif)

---
### 非比较排序
>利用键的取值范围、分布或位数等特点，有条件地做到线性时间。

#### 桶排序（bucket sort）
>e.g. 100万个数一次放不进内存，按值的范围分成1000个桶。一次读一个桶，排好再按桶的顺序拼起来。若大部分数都进了同一个桶，问题就又回来了。

```js
function bucketSort(arr) {
  arr = arr.slice(); // 浅复制

  // 初始化k=n/2个桶，预期向每个桶分配2个元素（可调整）
  const k = Math.max(1, Math.ceil(arr.length / 2));
  const buckets = [];
  for (let i = 0; i < k; i++) {
    buckets.push([]);
  }

  // 1. 将数组元素分配到各个桶中（分配桶的映射关系需要额外逻辑支持，这里用下面的假设）
  for (const num of arr) {
    // 假设：输入数据范围 [0, 1)，使用 num * k 映射到索引范围 [0, k-1]
    const i = Math.floor(num * k);
    // 将 num 添加进桶 i
    buckets[i].push(num);
  }
  // 2. 对各个桶执行排序
  for (const bucket of buckets) {
    // 使用内置排序函数，也可以替换成其他排序算法
    bucket.sort((a, b) => a - b);
  }
  // 3. 遍历桶合并结果
  let i = 0;
  for (const bucket of buckets) {
    for (const num of bucket) {
      arr[i++] = num;
    }
  }

  return arr;
}
```
>1. 思路：
>
>    1. 初始化k个桶，将n个元素分配到这些桶中；
>    2. 对每个桶内分别执行排序（不限定桶内排序方式）；
>    3. 按照桶的从小到大的顺序，合并结果。
>2. 本例按顺序入桶，桶内排序稳定时，整体也稳定。分桶不用逐对比较，桶内仍用到了比较排序。
>3. 时间复杂度：分桶和合并共花 $O(n+k)$，还要加上各桶排序的时间。若像本例一样，桶数 $k$ 与 $n$ 同阶，输入在 `[0, 1)` 内独立均匀分布，桶内排序至多用平方级时间，平均总时间为 $O(n+k)$。
>
>    所有数据都进同一个桶时，得对这 $n$ 个元素一起排序。e.g. 桶内用插入排序，最坏为 $O(n^2)$。本例用 `Array.prototype.sort()`，具体耗时取决于引擎实现。
>4. 分桶占 $O(n+k)$ 空间，桶内排序的额外空间另计。

![桶排序图](./images/bucket-sort-1.gif)

#### 计数排序（counting sort）
>把每个整数当作一个桶，桶里只记出现次数。若最小值为 `min`，就用 `countArr[x - min]` 记录整数 `x` 出现的次数。
>- 局限性：
>
>    1. 下标得是非负整数，映射时还要保留大小关系。e.g. 最小值是-3，就给每个数加3当下标，输出时再减3。
>    2. 本例要求输入是安全整数，且取值范围足够小，能按范围大小分配计数数组。只有两个元素也可能不合适，e.g. `[1, 10 ** 10]`。

```js
function countingSort(arr) {
    if (!arr.length) return [];

    var len = arr.length,
        min = arr[0],
        max = arr[0],
        countArr,
        newArr = [],
        i, j, k;

    // 先找最大、最小值。用 Math.max(...arr) 或 apply，数组太长可能超出参数个数限制
    for (i = 1; i < len; i++) {
        if (arr[i] < min) min = arr[i];
        if (arr[i] > max) max = arr[i];
    }

    countArr = new Array(max - min + 1).fill(0);
    for (i = 0; i < len; i++) {
        countArr[arr[i] - min]++;
    }

    // 前缀和：countArr[j] 表示小于等于 j + min 的元素个数
    for (j = 1; j < countArr.length; j++) {
        countArr[j] += countArr[j - 1];
    }

    for (k = len - 1; k >= 0; k--) {    /* 反向填充 */
        j = arr[k] - min;
        newArr[--countArr[j]] = arr[k];
    }

    return newArr;
}

console.assert(countingSort([2, 0, 2, 1]).join() === '0,1,2,2');
console.assert(countingSort([-1, 2, -3, -1]).join() === '-3,-1,-1,2');
const result = countingSort(Array(500000).fill(1));
console.assert(result.length === 500000 && result[0] === 1 && result[499999] === 1);
```
>1. 思路：
>
>    1. 先找最大、最小值，再开 `max - min + 1` 个桶，统计每个值出现的次数。
>    2. 从左往右累加。e.g. `min = -3` 时，若累加后 `countArr[2] === 4`，说明有 4 个数小于等于 `-1`。
>    3. 从后往前填结果数组。设当前元素对应桶 `j`，它该放的位置是 `countArr[j] - 1`。每放一个就把计数减 1，相等的元素仍保持原来的顺序。
>2. 稳定、非比较排序
>3. 时间复杂度： $O(n+k)$（k为最大值-最小值+1）
>
>    当 $k$ 不超过 $n$ 的常数倍时，时间复杂度为 $O(n)$。
>4. 空间复杂度： $O(n+k)$（$k$ 同上，非原地排序）

![计数排序图](./images/counting-sort-1.gif)

#### 基数排序（radix sort）
>基数排序按位分配元素。本例处理非负安全整数，按十进制从个位排到最高位，缺少的高位视为 0。

```js
function radixSort(arr) {
    arr = arr.slice();  // 浅复制
    if (arr.length < 2) return arr;

    var len = arr.length,
        i, bucket, max, maxLen, str, j, num, k, kLen;

    for (i = 0, bucket = []; i < 10; i++) { /* 创建十个空桶（10进制），每一位数循环先放入再倒出清空 */
        bucket[i] = [];
    }

    for (i = 1, max = arr[0]; i < len; i++) {   /* 获取元素最大值 */
        if (arr[i] > max) {
            max = arr[i];
        }
    }

    maxLen = max.toString(10).length;   // 获取最大值元素的位数

    for (i = 0; i < maxLen; i++) { /* LSD：从最低位（个位）到最高位，对每一个位数进行一次排序 */
        for (j = 0; j < len; j++) { /* 元素放入对应桶里 */
            str = arr[j].toString(10);

            if (str.length > i) {  /* 根据数字第i位上的数字放置对应的桶。e.g. i=0：个位数字放置相应桶；i=1：十位数字放置相应桶 */
                num = parseInt(str[str.length - 1 - i], 10);    // 获取i位置上的数字（i=0：个位；i=1：十位；i=2：百位...）
                bucket[num].push(arr[j]);
            } else {    /* 元素小于位数都放入第一个桶内（已经排序好的元素）；第一个桶还有放第i位是0的数，会在之后更高位被排序 */
                bucket[0].push(arr[j]);
            }
        }

        arr = [];   // 清空数组以便从桶中接收排序好的数组

        for (j = 0; j < 10; j++) {  /* 把每个桶内数组放回原始数组中（桶内不排序） */
            for (k = 0, kLen = bucket[j].length; k < kLen; k++) {
                arr.push(bucket[j][k]);
            }

            bucket[j] = [];
        }
    }

    return arr;
}
```
>1. 思路：
>
>    LSD：从最低位（个位）开始，依次进行一次排序，排序结束后再用已经排序过的内容进行高一位的排序。直到最高位排序结束。
>2. 稳定、非比较排序
>3. 时间复杂度：设最大位数为 $k$、进制为 $d$，取一位按常数时间计，逐位分配、收集共 $O(k(n+d))$。本例是十进制安全整数，转字符串的长度有上限。若改成任意精度整数，要另算每轮转字符串的成本。
>4. 空间复杂度： $O(n + d)$(d：进制)（非原地排序）

![基数排序图](./images/radix-sort-1.gif)

---
## 搜索算法（查找算法）

### 二分搜索（binary search，二分查找）
>下面的例子假设数组按数值升序排列，允许重复值，不含 `NaN`。普通二分搜索找到任意一个匹配项就可以返回。

一种基于分治策略的高效搜索算法，利用数据的有序性，每轮减少一半搜索范围，直至找到目标元素或搜索区间为空（左右边界越界）为止。

1. 循环：

    ```js
    function binarySearch(arr, searchVal) {
        var leftIndex = 0,
            rightIndex = arr.length - 1,
            middleIndex;
        // tips：`var targetIndex = -1;`

        while (leftIndex <= rightIndex) {
            middleIndex = Math.floor((leftIndex + rightIndex) / 2);

            if (searchVal < arr[middleIndex]) { /* 目标小于中间数，在小的一堆找 */
                rightIndex = middleIndex - 1;
            } else if (searchVal > arr[middleIndex]) {  /* 目标大于中间数，在大的一堆找 */
                leftIndex = middleIndex + 1;
            } else {    /* 找到 */
                // tips：若这里的数组包含重复数字并且查找第一个目标，则用`rightIndex = middleIndex - 1; targetIndex = middleIndex;`替换下一行
                return middleIndex;
            }
        }

        /* 不存在 */
        return -1;
        // tips：若这里的数组包含重复数字并且查找第一个目标，则用`return targetIndex;`替换上一行
    }
    ```

    >空间复杂度：O(1)。

>这里的区间是闭区间 `[leftIndex, rightIndex]`。两端相等时还有一个元素要查。排除中点后，下一轮才让边界越过它，避免反复检查同一个元素。

2. 递归：

    ```js
    function binarySearch(arr, searchVal, leftIndex, rightIndex) {
        if (typeof leftIndex === 'undefined' || typeof rightIndex === 'undefined') {
            leftIndex = 0;
            rightIndex = arr.length - 1;
        }

        var middle = Math.floor((rightIndex + leftIndex) / 2);

        if (leftIndex > rightIndex) {   /* 递归边界条件：不存在 */

            return -1;
        } else {
            if (searchVal < arr[middle]) { /* 目标小于中间数，在小的一堆找 */

                return binarySearch(arr, searchVal, leftIndex, middle - 1);
            } else if (searchVal > arr[middle]) {  /* 目标大于中间数，在大的一堆找 */

                return binarySearch(arr, searchVal, middle + 1, rightIndex);
            } else {    /* 递归边界条件：找到 */

                return middle;
            }
        }
    }
    ```

    >空间复杂度：O(log n)。

>1. 思路：
>
>    1. 在有序数组中查找某一特定元素的搜索算法，每一次比较都使搜索范围缩小一半；
>    2. 搜索过程从数组的中间元素开始：
>
>        1. 若中间元素正好是要查找的元素，则搜索过程结束；
>        2. 若某一特定元素大于或小于中间元素，则在数组大于或小于中间元素的那一半中查找，并且也从中间元素开始比较；
>        3. 若在某一步骤数组为空，则代表找不到。
>2. 时间复杂度： $O(log n)$

- <details>

    <summary>简单变形的二分搜索：</summary>

    两个函数都可能返回 `true`、`false` 或下标。下标 `0` 也是有效结果，判断没找到时要用 `result === false`。

    ```js
    /**
     * 针对Number型递增数组，从前往后 二分搜索，
     *   若数组存在target则返回`true`；若不存在则返回 `第一个大于target的数所在的数组下标`；若不存在大于target的数则返回 `false`
     * @param {number[]} arr  递增数组
     * @param {number} target 目标
     * @param {number} [start = 0] 数组开始下标
     * @param {number} [end = arr.length - 1] 数组结束下标
     * @return {boolean | number}
     */
    var hasTarget1 = function ({
      arr = [],
      target,
      start = 0,
      end = arr.length - 1,
    } = {}) {
      let left = start;
      let right = end;

      let foundBigger = false;

      while (left <= right) {
        const middle = Math.floor((left + right) / 2);
        if (arr[middle] > target) {
          right = middle - 1;
          foundBigger = middle;
        } else if (arr[middle] < target) {
          left = middle + 1;
        } else {
          return true;
        }
      }

      return foundBigger;
    };


    /**
     * 针对Number型递增数组，从后往前 二分搜索，
     *   若数组存在target则返回`true`；若不存在则返回 `第一个小于target的数所在的数组下标`；若不存在小于target的数则返回 `false`
     * @param {number[]} arr  递增数组
     * @param {number} target 目标
     * @param {number} [start = arr.length - 1] 数组开始下标
     * @param {number} [end = 0] 数组结束下标
     * @return {boolean | number}
     */
    var hasTarget2 = function ({
      arr = [],
      target,
      start = arr.length - 1,
      end = 0,
    } = {}) {
      let right = start;
      let left = end;

      let foundSmaller = false;

      while (right >= left) {
        const middle = Math.floor((right + left) / 2);
        if (arr[middle] > target) {
          right = middle - 1;
        } else if (arr[middle] < target) {
          left = middle + 1;
          foundSmaller = middle;
        } else {
          return true;
        }
      }

      return foundSmaller;
    };
    ```
    </details>

### 暴力搜索
最直接的办法，一个个找。无需预处理，最坏要看完全部n个元素，时间复杂度 $O(n)$。

1. “线性搜索”适用于数组和链表等线性数据结构。它从数据结构的一端开始，逐个访问元素，直到找到目标元素或到达另一端仍没有找到目标元素为止。
2. 遍历树和图，广度优先（BFS）从近到远一层层找，深度优先（DFS）沿一条路走到底，退回来再走下一条。

### 哈希搜索
1. 适合按键查找。若计算哈希值和比较键都是常数时间，键分布均匀且装载因子保持在合理范围，平均查找时间为 $O(1)$。
2. 一般不擅长按键的大小做范围查找。即便能记住插入顺序，也不等于按键的大小排好了序。
3. 上面的简易散列表固定用了 100 个桶。若所有键都落到同一个桶，顺序查找最坏要花 $O(n)$ 时间。
4. 要为桶、扩容预留空间。数据量大时，除了查找速度，还得看内存是否够用。

### 树查找
1. 二叉搜索树查一个键，按大小关系沿一条路径往下走，时间取决于树高。
2. 适合需要维护有序数据或范围查找的场景。
3. 在持续增删节点的过程中，二叉搜索树可能产生倾斜，时间复杂度劣化至 $O(n)$。
4. 若使用 AVL 树或红黑树，单个键的查找、插入、删除最坏为 $O(\log n)$。要输出 $k$ 个范围内的结果，还得算上访问这些结果的时间。
5. 数据在磁盘上时，用 B树 / B+树（多分路、树矮，少读盘）；数据库索引多用 B+树（见上文）。
