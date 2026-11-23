# 数据库使用

## 目录
1. [数据库](#数据库)
1. [服务安装、启动与连接](#服务安装启动与连接)

    1. [MySQL](#mysql服务安装启动与连接)
    1. [PostgreSQL](#postgresql服务安装启动与连接)
    1. [MongoDB](#mongodb服务安装启动与连接)
    1. [Redis](#redis服务安装启动与连接)
1. [关系型数据库](#关系型数据库)

    1. [MySQL](#mysql)
    1. [PostgreSQL](#postgresql)
1. [NoSQL 数据库](#nosql-数据库)

    1. [MongoDB](#mongodb)
    1. [Redis](#redis)
1. [知识点备忘](#知识点备忘)

---

数据库是有组织的数据集合，DBMS 是管理这些数据的软件。下文习惯上把 MySQL、Redis 等产品也叫数据库。

拿订单举例。[MySQL 或 PostgreSQL](#postgresql) 存订单，管事务和约束。[Redis](#redis) 缓存能重建的查询结果，读写怎么配合见 Cache Aside。

---

## 数据库

1. 数据库类型

    先看平时怎么读、怎么写，再核对查询、事务和分片能力。一个系统可以搭配用几种。

    | 数据模型 | 怎么用 | 常见产品 |
    | --- | --- | --- |
    | 关系型（RDBMS，relational database management system） | 一行一条记录，每列有类型。SQL 描述要什么，外键管引用，事务让多步修改一起提交 | Oracle、MySQL、PostgreSQL、SQL Server |
    | 文档（document-oriented） | 库 → 集合 → 文档 → 字段。BSON/JSON 能嵌套，适合结构常变的内容、配置和日志 | MongoDB、CouchDB |
    | 键值（key-value） | 按会话 ID 取会话，用原子命令计数、限流，缓存热点数据 | Redis、DynamoDB（也支持文档）。浏览器本地可用 IndexedDB 按键存取对象 |
    | 列族 / 宽列（column-family / wide-column） | 围绕行键或分区键查，如按设备和时间段查测量值。列定义因产品而异 | Cassandra、HBase、Bigtable |
    | 图（graph） | 用节点和边查多跳关系，适合社交、推荐、权限、知识图谱 | Neo4j、Amazon Neptune |
    | 搜索引擎 | 倒排索引按词找文档。做搜索副本时，主数据留业务库，另做索引更新和重建 | Elasticsearch、OpenSearch |

    - MySQL 官方读作 `My S-Q-L`，也有人读 `my sequel`。
    - NoSQL（Not only SQL）统称文档、键值、列族、图等非关系模型，广义上也包括搜索引擎。宽列容易跟列式存储混淆。ClickHouse 等分析型数据库按列压缩、扫描，Parquet 是列式文件格式。
    - 分布式系统说的 **CAP**，指网络分区时无法同时保证线性一致性和可用性（每个发给正常节点的请求都得到有效响应）。**BASE** 指基本可用、软状态、最终一致。
2. 关系型数据库的范式

    **为什么要拆表？** 员工表每行都写部门名，同一事实就存了多份。新部门没员工时没处填（插入异常），改名得改很多行（更新异常），删掉最后一个员工连部门也没了（删除异常）。能算出来又重复存的列也可能冗余。

    先分清几个键。

    - **候选键**能唯一定位一行，少一列就不行。一张表可以有多组，选一组做**主键**，非空且唯一。
    - **复合主键**也叫联合主键。`PRIMARY KEY (字段1, 字段2)` 要求同一表里两列合起来唯一，单列可以重复。跨表关联用外键或中间表。
    - **外键**引用本表或另一表的键，通常是主键或唯一键，由 DBMS 维护引用关系。

    1. **第一范式（1NF）**　每行的每个属性只取定义域里的一个原子值。算不算整体，看业务怎么用。电话号码要单独查、逐个验证，就在 `user_phone(user_id, phone)` 里一号一行，别拼成逗号串。
    2. **第二范式（2NF）**　在 1NF 上，每个非主属性（不属于任何候选键）都要**完全依赖**每个候选键。去掉键中任一列就不能决定它。只有单列候选键自然满足，有复合候选键就要查，哪怕主键只有一列。

        >e.g. 订单明细的主键是 `(order_id, product_id)`。只凭 `product_id` 就能查到**现在的商品名**，所以它放商品表。要在旧订单里显示**下单时的商品名**，就得在明细里另存一份快照。
    3. **第三范式（3NF）**　`X → A` 表示 X 相同，A 一定相同。对每个非平凡依赖（A 不在 X 中），要么 X 能唯一定位一行（超键），要么 A 属于某个候选键。

        >e.g. 员工表里 `dept_id → dept_name`，知道部门 ID 就知道部门名，却没法定位一名员工。部门名也不属于候选键，就拆到部门表。
    4. **巴斯-科德范式（BCNF）**　把 3NF 的第二种例外去掉。即使 A 属于候选键，X 也得是超键。满足 BCNF 就满足 3NF，仍可有多个候选键。

    业务库一般做到 3NF，必要时到 BCNF。4NF、5NF 分别处理多值依赖和连接依赖。拆前想清楚每列记的是什么事实，拆后看 JOIN 能否还原、原有约束还能否由数据库维护。

    >e.g. 订单里存**当前姓名**，用户改名就要同步副本。存**下单时的姓名**，记的是当时的事实，用户改名也别动它。
3. 数据库设计

    1. **需求分析，拿订单走一遍**

        | 要问什么 | e.g. |
        | --- | --- |
        | 存谁、发生了什么、现在怎样？ | 订单是实体，支付成功是事件，状态从待付变已付。用户、商品、店铺也是能单独辨认的实体。状态可用枚举表示，要追溯每次变化就得记事件和时间 |
        | 存哪些属性？ | 用户有邮箱、昵称、注册时间。邮箱要全局唯一就加唯一约束，昵称可以为空，订单的 `user_id` 必填。默认值管省略列的情况，能否写 `NULL` 另看约束 |
        | 留多久、长多快？ | 会话 30 分钟过期，订单几年后归档。访问日志日增千万行，要考虑分区、分表或独立存放 |
        | 读多还是写多？ | 商品详情读多写少，可缓存。埋点写得多，加一个索引就多一份写入成本 |
        | 能晚一点更新吗？ | 扣库存要带余量条件原子更新，或在事务里锁住再查。主页粉丝数可以靠消息异步更新 |
        | 一定要进业务库吗？ | 大文件进对象存储，库里只留 URL。验证码、限流用 Redis。搜索索引、报表可重建。临时 UI 状态、纯缓存一般不建实体表 |

    2. **逻辑设计，画 ER 图看基数，再检查范式和键**

        - 一对多。一个用户多笔订单，外键放订单表。
        - 一对一。用户最多一份资料，`user_profile.user_id` 同时做主键和外键。只加外键，一个用户仍能有多份资料。
        - 多对多。订单和商品用中间表存两侧外键。每单每种商品限一行，`(order_id, product_id)` 做复合主键或加联合唯一约束。允许拆多行就加订单行号区分。
        - 列表只查 `user(id, name)`。敏感或大字段可垂直拆分，如 `user_private(user_id, id_card, password_hash)` 单独控权限。少用字段放扩展表 `user_profile(user_id, bio, …)`，进详情再 JOIN。两边都要的列不用拆。

    3. **物理设计，落到具体数据库**

        - 按事务要求、生态、运维和团队经验选 DBMS。库、表、字段统一命名，如 `snake_case`。少用 `data1`、`tmp` 或难懂的缩写，团队缩写记进文档。
        - 数量用数值，保留前导零的邮编用字符串。定长 `CHAR`、变长 `VARCHAR`、超长文本用 `TEXT` 或对象存储。金额用 `DECIMAL` 或整数分，避开 `FLOAT`、`DOUBLE`。
        - **绝对时刻**　PostgreSQL `timestamptz` 和 MySQL `TIMESTAMP` 都按会话时区显示。MySQL 8.4 的 `TIMESTAMP` 上限在 2038 年，超出可约定用 `DATETIME` 存 UTC。
        - **当地日期时间**　PostgreSQL `timestamp` 和 MySQL `DATETIME` 不存时区。需要还原为绝对时刻时，另存时区，并处理夏令时导致的时间缺失或重复。
        - 主键要短、稳定。自增 ID 和 UUID 怎么选，看是否多节点发号、对索引写入影响多大。用 `deleted_at` 软删除，先约定查询包不包含已删行。
        - 照真实 `WHERE`、`JOIN`、`ORDER BY` 建索引，代价是空间和额外写入。看执行计划和实测再决定是否用冗余列、汇总表、物化视图减少热点列表和报表的联表次数。
        - 反范式要说清**谁改、何时改**。订单缓存当前姓名，可在改名事务里同步更新，或提交后异步刷新。异步要约定能晚多久、失败怎么补。历史快照则保留原值。

    4. **维护优化**

        - 维护数据字典和变更记录。大改重看需求、逻辑和物理设计。优先加表、加列。改类型、删列、收紧约束前，安排历史数据迁移和新旧应用并行读写的兼容期。
        - 按执行计划和实际负载评估索引。删之前查低频任务、唯一约束和外键有没有用到。
        - **按月分区**　订单按 `created_at` 分区，按日期查可裁剪分区，整月归档也方便。先看能否保住主键和外键。

            >MySQL 8.4 要求每个唯一键（含主键）包含分区表达式用到的列。`id` 改成 `(id, created_at)`，同一 ID 换个时间就能再插一行。InnoDB 分区表既不能建外键，也不能被外键引用。要保留订单 ID 唯一和明细外键，可把历史订单移到归档表。
        - **分片和冷热分离**　单机容量或写吞吐不够，可按 `user_id` 分到多机，跨用户查询可能要跑多个分片。冷热分离按访问频率选存储位置。
4. 事务（transaction）

    转账时，扣款和入账得一起生效。把两步放在同一事务里，成功就提交，失败就回滚。回滚只撤销本事务内可回滚的修改，发出去的邮件、HTTP 请求收不回来。

    **拿转账讲 ACID**

    - **原子性（atomicity）**　要么两边都改，要么都不改。
    - **一致性（consistency）**　假设没有手续费，两边余额合计不变。业务规则和数据库约束一起保证。
    - **隔离性（isolation）**　同时有人转账、查余额，能读到哪些修改、哪些操作得等或重试，跟隔离级别和读写方式有关。
    - **持久性（durability）**　提交后宕机也能恢复，靠日志和落盘。

    **并发读写时，可能读到什么？**

    - 脏读，读到了别人还没提交的修改。
    - 不可重复读，读同一行，别人提交更新或删除后，第二次结果变了。
    - 幻读，用同一条件查，别人提交插入、删除或改变匹配条件的更新后，匹配的行变了。

    标准隔离级别从弱到强是 `READ UNCOMMITTED`、`READ COMMITTED`、`REPEATABLE READ`、`SERIALIZABLE`。各级别的区别与设置见 [MySQL](#mysql) 的事务、隔离与锁。两库默认行为见 [PostgreSQL 与 MySQL 的主要区别](#postgresql-与-mysql-对比)。

    **并发写入**

    1. **防止重复插入**　用主键或唯一约束保证唯一性。先查再插仍有并发冲突。两库的唯一约束默认允许多个 `NULL`，必填列还要加 `NOT NULL`。
    2. **乐观锁**　改个人资料很少撞车，可先读后改。`UPDATE … SET …, version = version + 1 WHERE id=? AND version=?`。只验旧版本、不抬版本，下一个拿旧版本的人也能写。影响 0 行说明记录没了或版本变了，重读后再决定是否重试。
    3. **悲观锁**　必须先读再判断，就在同一事务、同一连接里 `SELECT … FOR UPDATE`，查完再写。冲突的写入会等锁，也可能超时或死锁。持锁时别调 HTTP / RPC。只依赖本行就能判断时，可像后面扣库存那样一条 SQL 完成。

    唯一约束和锁可以一起用。跨服务要发消息，可把业务变更和待发事件放进同一本地事务（事务发件箱，outbox）。提交后独立投递，失败重试，消费端按事件 ID 去重。

---

## 服务安装、启动与连接

以下在 macOS 本地执行，已装 Homebrew，用当前用户。`brew services` 后接操作和包名。

- `start` 立即启动并设为登录时启动，只跑这一次用 `run`。
- `info` 看状态，`restart` 重启，`stop` 停止并取消登录时启动。
- `brew services list` 列出所有受管服务。

### `MySQL`服务安装、启动与连接

**先看数据目录。** Homebrew 的 `mysql` 和 `mysql@8.4` 默认共用 `$(brew --prefix)/var/mysql`。已有别的版本的数据就另开独立实例练习。以下在全新环境装 MySQL 8.4 LTS，`export` 只给当前终端选 8.4 客户端。

```shell
brew install mysql@8.4
export PATH="$(brew --prefix mysql@8.4)/bin:$PATH"
brew services start mysql@8.4
```

Homebrew 新初始化的本地实例默认 `root` 密码为空，可用 `mysql -u root` 连接。首次启动后用 `mysql_secure_installation` 设密码，之后用 `mysql -u root -p` 登录。连已有库要换账号和库名。大写 `-P` 指定 TCP 端口，小写 `-p` 提示输入密码。

```shell
mysql -h 127.0.0.1 -P 3306 -u app_user -p -D app_db --default-character-set=utf8mb4
```

> 在 `mysql>` 输入 `SELECT VERSION();` 可确认服务端版本。SQL 以 `;` 或 `\g` 执行，`\?` 列出客户端命令，`HELP SELECT;` 查询 SQL 帮助，`\q` 退出。

### PostgreSQL服务安装、启动与连接

Homebrew 首次安装 PostgreSQL 17 时会初始化数据目录。初始超级用户默认与运行 `initdb` 的 macOS 用户同名。

```shell
brew install postgresql@17
export PATH="$(brew --prefix postgresql@17)/bin:$PATH"
brew services start postgresql@17
psql -h 127.0.0.1 -p 5432 -U "$(id -un)" -d postgres
```

同一数据目录一次只能启动一个实例。需要在前台看日志时，用 `postgres -D "$(brew --prefix)/var/postgresql@17"` 代替 `brew services start`。`export` 只对当前终端及其子进程生效。

在 `psql` 中，SQL 以分号结束。反斜杠命令单独占一行，不加分号。

| 操作 | 命令 |
| --- | --- |
| 连接与库 | `\conninfo` 查看连接，`\l` 列出数据库，`\c` 后接库名重连 |
| 角色与模式 | `\du` 列出角色，`\dn` 列出模式，`SHOW search_path;` 查看搜索顺序 |
| 表结构 | `\dt` 列出可见表，`\d` 后接表名查看列、约束和索引，`\d+` 查看详情 |
| 调整显示 | `\x auto` 自动展开宽结果，`\x off` 恢复默认显示，分页时按 `q` 返回 |
| 帮助与退出 | `\?` 查看客户端命令，`\h` 查看 SQL 语法，`\q` 退出 |

`psql` 的 `-h`、`-p`、`-U`、`-d` 分别指定主机、端口、角色和数据库。`-c` 执行命令，`-f` 执行文件，已有连接用 `\i` 读取文件。`-X` 跳过启动配置，`-v ON_ERROR_STOP=1` 遇错停止，已提交的操作不会回滚。

>在 `BEGIN` 开启的事务里，一条 SQL 报错后再查，往往只看到「当前事务已中止」。先往上找第一条错误。用 `ROLLBACK;` 结束这笔事务，有事先设好的保存点也可用 `ROLLBACK TO SAVEPOINT 保存点名;` 退回后继续。

### MongoDB服务安装、启动与连接

MongoDB Community 8.0 自带 `mongosh`。安装前核对 macOS 和处理器要求。下例用 Homebrew 6.0+ 首次安装，旧版跳过 `brew trust mongodb/brew`。

```shell
brew tap mongodb/brew
brew trust mongodb/brew
brew install mongodb-community@8.0
brew services start mongodb-community@8.0
mongosh 'mongodb://127.0.0.1:27017'
```

启用认证后，**认证库填创建用户的库**。如 `app_user` 建在 `admin`，要访问 `app_db`，用 `mongosh 'mongodb://127.0.0.1:27017/app_db' --username app_user --authenticationDatabase admin`，按提示输密码。

> 在 `mongosh` 中，`help` 查看帮助，`exit` 退出。`use` 切换当前数据库，首次插入文档时会创建尚不存在的数据库和集合。以下示例在本地练习库中操作本次插入的文档。

```text
db.runCommand({ ping: 1 })
show dbs
use db_notes_demo
db
const result = db.items.insertOne({ name: "coffee", stock: 3 })
db.items.find({ name: "coffee" }).sort({ stock: -1 }).limit(5)
db.items.countDocuments({ name: "coffee" })
db.items.updateOne({ _id: result.insertedId }, { $set: { stock: 2 } })
db.items.deleteOne({ _id: result.insertedId })
show collections
```

### Redis服务安装、启动与连接

使用支持 `brew services` 的 Homebrew `redis` formula。默认连接本机 `127.0.0.1:6379` 的逻辑库 0。

```shell
brew install redis
brew services start redis
redis-cli PING
redis-cli INFO server
redis-cli
```

- **看前台日志**　用 `redis-server "$(brew --prefix)/etc/redis.conf" --daemonize no` 代替 `brew services start redis`，另开终端连接。
- **连其他实例**　`redis-cli -h 主机 -p 端口 -n 库号 PING`。需认证就加 `--askpass` 交互输密码，ACL 命名用户再加 `--user 用户名`。
- **TLS**　`redis-cli -u 'rediss://主机:端口/库号' --askpass PING`。

>`PING` 应返回 `PONG`，`INFO server` 可查看服务端版本和运行时间。单独运行 `redis-cli` 会进入交互终端，可用 `HELP SET` 查看帮助，输入 `quit` 退出。

在交互终端逐行执行。`SET ... NX` 返回 `OK`，趁没过期，`GET` 能读到 `hello`，`TTL` 能看剩余秒数。

>同样是 `(nil)`，看哪条命令返回的。`SET ... NX` 返回它，说明键已存在，换个练习键名。60 秒过期后 `GET` 返回它，说明键已经没了。

```text
SET demo:greeting hello EX 60 NX
GET demo:greeting
TTL demo:greeting
```

> `NX` 表示仅在键不存在时写入，`EX` 和 `PX` 分别以秒和毫秒设置过期时间。普通 `SET` 覆盖已有键时会清除原过期时间，需保留时可用 `KEEPTTL`。

---

## 关系型数据库

### MySQL

以 **MySQL 8.4 LTS + InnoDB** 为例。同一服务可建多个库（`DATABASE` 和 `SCHEMA` 同义），一个库里可建多张表。Java 后端通过 JDBC 访问，也可用 MyBatis 封装 SQL。

默认引擎 InnoDB 支持事务、崩溃恢复和行级锁。普通索引用 B+ 树，行按聚簇索引保存。老表若用 MyISAM，只有表级锁，不支持事务。

1. **表与约束**

    | 概念 | 要点 |
    | --- | --- |
    | 表 / 行 / 列 | 一类对象 / 一条记录 / 属性 |
    | 主键 | 优先选短且稳定的键。业务号可能变化时，可单设主键，再对业务号加 `UNIQUE` |
    | 字符集 | `utf8mb4` |
    | `NULL` | 未知/不存在 ≠ `''` / `0` |
    | 校验 | 前端校验及时提示用户，数据库约束对所有写入方生效 |

    | 约束 | 作用 | 注意 |
    | --- | --- | --- |
    | `NOT NULL` / `DEFAULT` | 禁空 / 默认值 | 例如 `qty INT DEFAULT 1`：插入时省略 `qty` 会得到 1，显式传 `NULL` 会保存空值。必填需另加 `NOT NULL` |
    | `PRIMARY KEY` | 非空且唯一 | 每表一个，可多列 |
    | `UNIQUE` | 非空值不重复 | MySQL 允许多个 `NULL`。若要求每行都有唯一业务号，配合 `NOT NULL` |
    | `CHECK` | 行内条件 | 检查表达式为 FALSE 才拒绝写入。`CHECK (price > 0)` 允许空价，必填时再加 `NOT NULL` |
    | `FOREIGN KEY` | 引用完整性 | 写明 `ON DELETE` 和 `ON UPDATE`，别默认级联删除 |

    有外键，建表先父后子，删表先子后父。一对一给外键加 `UNIQUE`，一对多把外键放在「多」侧，多对多经中间表关联两次。

    | 操作 | 含义 |
    | --- | --- |
    | `TRUNCATE` | 清空留结构。InnoDB 中属于 **DDL**，隐式提交、不可 `ROLLBACK`，重置 `AUTO_INCREMENT`。其他表有外键指向它时会失败，改 `DELETE` 也要遵守外键约束 |
    | `DROP TABLE` / `DATABASE` | 删除对象 |
    | `COMMENT` | 表或列的元数据，用 `SHOW CREATE TABLE` 看。改列注释要用 `MODIFY` 或 `CHANGE` 写全列定义 |

1. **查询与改数据**

    SQL 是声明式：写「要什么」，优化器决定「怎么拿」。

    | 主题 | 规则 |
    | --- | --- |
    | 注释 | `--` 后要有空格，`#` 是 MySQL 扩展，`/* */` 可跨行。别把逗号跟列名一起注释掉 |
    | `INSERT` | 写明列名，批量有上限，单包别太大 |
    | `SELECT` | 只取需要的列 |
    | `UPDATE` / `DELETE` | 不带 `WHERE` 就动全表。手工操作可先查范围。查完到写入之间数据可能变，关键条件还得写进 SQL |
    | 空值 | `IS NULL` / `IS NOT NULL`，不要 `= NULL` |
    | 理解顺序 | `FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT`（写作辅助序，非引擎真实执行序） |

    | 易混 | 记法 |
    | --- | --- |
    | `WHERE` 和 `HAVING` | 前者筛行，后者筛聚合结果。`COUNT`、`SUM` 不能放进 `WHERE` |
    | `DISTINCT` | 按选出的整行去重，分组统计用 `GROUP BY` |
    | `INNER JOIN` | 两边都匹配才留 |
    | `LEFT JOIN` | 保留左表全部。右表条件放 `ON`，放进 `WHERE` 可能滤掉未匹配的行 |
    | N+1 | 查一页 N 笔订单，再逐单查明细，共 N+1 次。可先取一页订单，再用一次 `WHERE order_id IN (...)` 取这页的全部明细。用 `JOIN` 也要先给订单分页，否则一单多行，`LIMIT 10` 可能连一单都没取全 |
    | 深分页 | 按 `ORDER BY created_at DESC, id DESC`，下页取比末行更早，或同一时间 ID 更小的行，沿用排序和 `LIMIT`。时间须非空、ID 唯一，可配索引 `(created_at, id)` |
    | `LIMIT` | 列表设上限，别让前端传无界 `pageSize` |

    | 视图 | 要点 |
    | --- | --- |
    | 是什么 | 给 `SELECT` 起名。普通视图不另存数据 |
    | 物化 | MySQL 没有物化视图。可建表再 `INSERT`，底表改了要自己刷新 |
    | 写入 | 改的是底表。含 `GROUP BY` 或聚合的视图不可更新，部分内连接视图一次可更新一张底表 |
    | `WITH CHECK OPTION` | 拒绝写出视图条件外的行 |
    | `DROP VIEW` | 不删底表 |

1. **索引与 `EXPLAIN`**

    索引占空间，写入时还得维护。按过滤、关联、排序条件选，定位待更新行也能缩小扫描和加锁范围。

    - **单列索引**能按该列做等值或范围查找。**复合索引**先看常用等值条件，再看范围和排序。
    - e.g. `(列1, 列2)` 先按列 1 排，再按列 2 排。查 `列1=?` 或 `列1=? AND 列2=?` 都能用最左前缀。只查列 2 通常找不到连续区间，优化器仍可能扫索引，满足条件时可用跳跃扫描（Skip Scan）。
    - 普通索引和唯一索引都能查，也都允许多个 `NULL`。唯一索引拒绝重复的非空值，一张表可有多组。主键只有一组，且非空。

    | 要点 | 说明 |
    | --- | --- |
    | `UNIQUE` 约束 | 自动建唯一索引，相当于 `CREATE UNIQUE INDEX`。在 `SHOW INDEX` 中看 `Non_unique=0` |
    | 组合唯一 | `UNIQUE(user_id, sku_id)` 允许不同用户选同一 SKU，`UNIQUE(sku_id)` 不允许重复的非空 SKU |
    | 聚簇 | 声明主键时，InnoDB 把整行放在主键索引的叶子。二级索引带主键值，缺列就按主键回表。展示顺序靠 `ORDER BY` |
    | 覆盖索引 | 查询所需的列全在一个索引里，通常省去回表。如主键是 `id`，二级索引 `(user_id)` 即可覆盖 `SELECT id FROM orders WHERE user_id = ?` |
    | 扫得多 | `LIKE '%xx'` 没固定前缀。对索引列做函数运算或隐式类型转换，也可能妨碍普通索引定位。`OR` 仍可能合并多个索引，看执行计划 |
    | `IN` / `NOT IN` | 排除集合里有 `NULL`，如 `3 NOT IN (1, NULL)`，结果是 UNKNOWN，`WHERE` 会滤掉这一行。按业务的空值规则考虑 `NOT EXISTS` |
    | 驱动表 | 小结果集驱动大表是嵌套循环的直觉，实际看优化器怎么改写 |
    | 批量写 | 短事务、限制批次，少锁时间、少日志抖动 |
    | `EXPLAIN` | 表格里 `key` 看选中索引，`type` 看访问方式，`rows`、`filtered` 是估算，`Extra` 看额外排序、临时表。`EXPLAIN ANALYZE SELECT ...` **会执行语句**，能看实际行数、耗时、循环次数 |

1. **事务、隔离与锁**

    默认自动提交，单条 DML 会自行提交。多步修改要一起生效，就在**同一连接**上 `START TRANSACTION`，全部成功后 `COMMIT`，放弃就 `ROLLBACK`。

    | 主题 | 规则 |
    | --- | --- |
    | 边界 | 只放必须同成同败的操作，HTTP、RPC、发 MQ 放事务外 |
    | 幂等 | 重复点击靠接口幂等。`UNIQUE` 只挡同一个键，挡不住两次不同下单 |
    | DDL 与 DML | DDL 常隐式提交。多数 DML 错误只撤该句，业务无法继续就整笔 `ROLLBACK` |
    | 死锁 | InnoDB 整笔回滚被选中的事务，重试要从头来 |
    | `UPDATE` 行数 | 同值更新默认改动 0 行。MySQL Connector/J 默认 `useAffectedRows=false`，启用 `CLIENT_FOUND_ROWS`，返回匹配行数。要识别变化就把原状态写进 `WHERE`。同一连接紧接着查 `SELECT ROW_COUNT();` 可看计数 |
    | `SAVEPOINT` | 用 `ROLLBACK TO` 退回保存点再继续，后面的保存点失效 |
    | 重试 | 等锁超时默认只撤当前语句。启用 `innodb_rollback_on_timeout` 就要整笔重试。唯一键冲突按业务判断重复或报错，保留幂等键 |
    | 客户端 | `mysql>` 粘贴可能遇错继续，`mysql < 文件` 默认遇错停。JDBC 抛异常后由调用方处理。事务仍活跃就要显式提交或回滚 |

    三种异常的含义见上文事务。下表按 InnoDB，另见[PostgreSQL 与 MySQL 的主要区别](#postgresql-与-mysql-对比)。

    | 隔离级别 | 脏读 | 不可重复读 | 幻读 | 说明 |
    | --- | --- | --- | --- | --- |
    | `READ UNCOMMITTED` | 可能 | 可能 | 可能 | 几乎不用 |
    | `READ COMMITTED` | 否 | 可能 | 可能 | 每次一致性读见当时已提交 |
    | `REPEATABLE READ` | 否 | 否 | 重复快照读看不到并发提交的新行 | InnoDB 默认。首次一致性读建立快照；锁定读及写操作访问当前版本，可能与之前的快照读所见不同 |
    | `SERIALIZABLE` | 否 | 否 | 否 | 结果须等价于某个串行执行顺序；冲突时可能等待或中止事务 |

    隔离级别在事务开始前设。事务里调 `SET SESSION TRANSACTION` 只影响后续事务。默认自动提交时，想比较两次快照读，得把它们放进同一显式事务。

    | 范围 | 写法 |
    | --- | --- |
    | 本连接之后 | `SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;` |
    | 仅下一事务 | `SET TRANSACTION ISOLATION LEVEL REPEATABLE READ;` 然后 `START TRANSACTION`；该事务结束回到会话级别 |
    | 查看会话默认值 | `SELECT @@SESSION.transaction_isolation;`；这项查询无法验证仅对下一事务设置的覆盖值 |

    >`SET GLOBAL transaction_isolation` 只影响之后新建的会话。JDBC / Spring 见下一节。

    | 机制 | 含义 |
    | --- | --- |
    | MVCC | 一致性读按快照判断哪些版本可见，也能看到本事务此前的修改。长时间持有快照会拖慢旧版本清理 |
    | `FOR UPDATE` | 将读取和依赖该结果的写入放在同一显式事务内；提交或回滚时释放锁 |
    | 行锁范围 | 锁加在扫描到的索引记录上。没有合适索引时可能锁住大量记录，阻塞其他写入 |
    | 间隙锁 | `REPEATABLE READ` 下，按主键等值查到已有行时，只需锁住该记录。范围锁定读还可锁住索引记录之间的间隙，阻止其他事务往相应间隙插入。 |

    在已选中练习数据库的新连接中，按默认自动提交设置，用临时库存表试扣 1 件。把余量条件和扣减写进同一条语句，应用就能按受影响行数决定是否建单。

    ```sql
    CREATE TEMPORARY TABLE demo_inventory (
        sku_id BIGINT PRIMARY KEY,
        stock INT NOT NULL
    ) ENGINE=InnoDB;
    INSERT INTO demo_inventory (sku_id, stock) VALUES (42, 1);

    START TRANSACTION;
    UPDATE demo_inventory SET stock = stock - 1 WHERE sku_id = 42 AND stock >= 1;
    SELECT ROW_COUNT();  -- 1 表示已扣减，0 表示商品不存在或库存不足
    ROLLBACK;            -- 演示结束。实际下单仅在扣减和建单都成功后提交
    SELECT stock FROM demo_inventory WHERE sku_id = 42;  -- 回滚后仍为 1
    ```

    >在 `ROLLBACK` 前再执行一次上面的 `UPDATE` 和 `SELECT ROW_COUNT();`，这回返回 0。临时表只对本连接可见，另开连接建同名临时表，扣的是另一份库存。

1. **Java 访问**

    原生 JDBC 从连接池获取 `Connection`，调用 `setAutoCommit(false)` 后在同一连接上完成多步写入，失败时回滚。使用 Spring 时通常在 Service 方法上声明事务，由事务管理器负责提交或回滚。

    | MySQL | Java | 注意 |
    | --- | --- | --- |
    | `DECIMAL` | `BigDecimal` | 定精度/舍入；比较用 `compareTo` |
    | `INT`/`BIGINT` | `Integer`/`Long` | 可空用包装类；`BIGINT UNSIGNED` 可能超 `long` |
    | `DATE`/`DATETIME`/`TIMESTAMP` | `LocalDate`/`LocalDateTime`/`java.sql.Timestamp`（可转 `Instant`） | `DATETIME` 无时区；读写绝对时间时统一连接时区 |
    | `JSON` | `String` 或对象 | 统一序列化；高频查询字段拆普通列 |

    | 主题 | 规则 |
    | --- | --- |
    | 参数 | 值用绑定 / `#{}` 防注入；`${}` 只许白名单标识符（表名、列名） |
    | [连接池](../Java学习笔记/README.md#jdbc-与数据库访问演进) | `每实例池上限 × 实例数 + 其他客户端` < `max_connections`，留余量给管理与批跑 |
    | ORM | MyBatis、JPA、Sequelize 等省样板，仍要看生成 SQL；事务边界、批量、索引要自己管 |
    | `@Transactional` | 在 Spring 默认的代理模式下，同类自调用不经过代理。JDBC 事务绑定当前线程。默认情况下，未捕获的 `RuntimeException` / `Error` 触发回滚，受检异常可用 `rollbackFor` 配置。 |
    | 隔离级别 JDBC | 第一条 SQL 前 `connection.setTransactionIsolation(Connection.TRANSACTION_READ_COMMITTED)`；常量还有 `TRANSACTION_READ_UNCOMMITTED`、`TRANSACTION_REPEATABLE_READ`、`TRANSACTION_SERIALIZABLE` |
    | 隔离级别 Spring | `@Transactional(isolation = Isolation.READ_COMMITTED)` 在开启新的物理事务时生效，`Isolation.DEFAULT` 沿用底层设置。`REQUIRED` 加入已有事务时沿用外层隔离级别，JDBC 的 `NESTED` 在已有事务中使用保存点，`REQUIRES_NEW` 则新开事务。编程式可用 `TransactionTemplate.setIsolationLevel(...)` |
    | 跨边界 | 跨库/HTTP/MQ 靠 outbox、重试、消费幂等 |

1. **复制、迁移、备份、监控**

    | 主题 | 要点 |
    | --- | --- |
    | redo / binlog | 崩溃恢复 / 复制与时间点恢复；**都不能替代备份**（PostgreSQL 的 WAL 同理） |
    | 复制 | 读扩展与容灾；默认异步，误删也会跟上副本。复制本身不是备份 |
    | 读自己 | 刚写再读走主库；事务内勿切副本 |
    | 高可用 | 自动切换仍可能丢数据；约定可接受的数据丢失时间窗口（RPO）和恢复服务的目标时长（RTO） |
    | 安全 | 最小权限，生产不用超级用户跑业务；TLS；密码与连接串不进仓库、代码、日志 |
    | DDL | 结构变更走版本化迁移（可回滚或向前兼容）；大表先估锁、磁盘、复制延迟 |
    | 备份 | 定期全量 + 按需增量；定范围、保留期、恢复目标，并在隔离环境演练恢复 |
    | 监控 | 连接等待、慢 SQL、扫描行、锁等待、I/O、复制延迟。扩展顺序：索引 / SQL / 缓存 / 归档 → 读写分离 → 分库分表（见 [知识点备忘](#知识点备忘)） |

    | 诊断命令 | 用途 |
    | --- | --- |
    | `EXPLAIN` | 是否走索引、估扫行数 |
    | `SHOW FULL PROCESSLIST` | 谁在连、跑哪条、卡多久 |
    | `SHOW VARIABLES` / `SHOW STATUS` | 配置 / 运行指标；查看实例累计指标用 `SHOW GLOBAL STATUS` |
    | `SHOW WARNINGS` | 上一条截断、类型转换等 |
    | `SHOW CREATE TABLE` / `VIEW` / `DATABASE` | 对象定义 |
    | `SHOW GRANTS` | 权限 |
    | `SELECT DATABASE()` | 当前库 |

- <details>

    <summary>列类型</summary>

    >`NULL` 不是类型；能否空由 `NULL`/`NOT NULL` 决定。

    | 用途 | 类型 |
    | --- | --- |
    | 主键 | `BIGINT UNSIGNED AUTO_INCREMENT` |
    | 金额 | `DECIMAL(p,s)`，不用 `FLOAT`/`DOUBLE` |
    | 短文本 | `VARCHAR(n)` + `utf8mb4` |
    | 长文本 / 字节 | `TEXT` / `BLOB` |
    | 日期时间 | `DATE`；墙上时间 `DATETIME`；带时区换算 `TIMESTAMP` |
    | 真假 | `BOOLEAN` 是 `TINYINT(1)` 的别名。仅允许 0、1 时可用 `flag BOOLEAN NOT NULL CHECK (flag IN (0, 1))` |
    | 半结构化 | `JSON`（常查字段仍拆列） |

    | 类 | 要点 |
    | --- | --- |
    | 整数 | `TINYINT`～`BIGINT`；`UNSIGNED` 非负；`INT(11)` 的 `11` 是弃用显示宽度 |
    | 浮点 | `FLOAT`/`DOUBLE` 保存近似值，适合容许舍入误差的测量、统计等数据 |
    | 位 / 别名 | `BIT(n)`；`SERIAL` = `BIGINT UNSIGNED NOT NULL AUTO_INCREMENT UNIQUE` |
    | 时间 | `TIME` 可表时长；`fsp` 0～6；`YEAR` 只管年；`TIMESTAMP` ≈1970～2038 |
    | 定长串 | `CHAR`；`BINARY`/`VARBINARY` 按字节 |
    | 大对象 | `TINY`/`MEDIUM`/`LONG` + `TEXT`/`BLOB` |
    | `ENUM`/`SET` | 固定小集合；会变或要外键则拆表 |
    | 空间 | `POINT` 等 GIS |
    | 向量 | `VECTOR(n)` 自 9.0，**8.4 没有** |
    | 整数别名 | `INT1`、`INT2`、`INT3`、`INT4`、`INT8` 依次代表 `TINYINT`、`SMALLINT`、`MEDIUMINT`、`INT`、`BIGINT` |

    </details>

- <details>

    <summary>标识符与引号</summary>

    | 东西 | 写法 | 例子 |
    | --- | --- | --- |
    | 标识符 | 反引号 `` ` `` | `` SELECT `order-id` FROM `t` `` |
    | 字符串值 | 单引号 `'` | `WHERE name = 'Alice'` |
    | 数字 / 布尔 / `NULL` | 不加引号 | `WHERE id = 1` |

    >含 `-` 或空格、全为数字或使用保留字的标识符用反引号；以数字开头本身不要求加引号。优先 `snake_case`。串内 `'` 写成 `''`。双引号 `"` 勿当默认：无 `ANSI_QUOTES` 当字符串，有则当标识符 → 字符串只用 `'`。

    ```sql
    SELECT 'order-id' FROM t;   -- 常量
    SELECT `order-id` FROM t;   -- 列
    ```

    </details>

- <details>

    <summary>常用命令</summary>

    >以下是独立命令示例。SQL 在 `mysql>` 执行，`「...」` 替换为实际名称、值或条件。

    ```sql
    -- 库
    SHOW DATABASES;
    CREATE DATABASE IF NOT EXISTS 「库」;
    USE 「库」;
    SELECT DATABASE();
    SHOW CREATE DATABASE 「库」;
    -- 删除整个库：DROP DATABASE IF EXISTS 「库」;

    -- 表
    CREATE TABLE IF NOT EXISTS 「表」 (
        id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
        name VARCHAR(255) NOT NULL COMMENT '「列注释」',
        PRIMARY KEY (id)
    ) COMMENT='「表注释」';
    SHOW TABLES; DESCRIBE 「表」; SHOW CREATE TABLE 「表」;
    ALTER TABLE 「表」 ADD COLUMN remark VARCHAR(100);
    ALTER TABLE 「表」 MODIFY COLUMN remark VARCHAR(200);
    -- 删除列：ALTER TABLE 「表」 DROP COLUMN remark;
    ALTER TABLE 「表」 RENAME COLUMN 「旧」 TO 「新」;
    RENAME TABLE 「旧」 TO 「新」;
    -- 清空表：TRUNCATE TABLE 「表」;  属于 DDL，不可 ROLLBACK
    -- 删除表：DROP TABLE IF EXISTS 「表」;

    -- CRUD（UPDATE/DELETE 先同一 WHERE 查出再改）
    INSERT INTO 「表」 (「列1」, 「列2」) VALUES ('「值1」', '「值2」');
    SELECT 「列」 FROM 「表」 WHERE 「条件」;
    UPDATE 「表」 SET 「列」 = '「新值」' WHERE 「条件」;
    DELETE FROM 「表」 WHERE 「条件」;
    SELECT DISTINCT 「列」 FROM 「表」 WHERE 「条件」 ORDER BY 「列」 DESC LIMIT 「n」 OFFSET 「m」;
    SELECT 「列」, COUNT(*) AS total FROM 「表」 GROUP BY 「列」 HAVING COUNT(*) >= 10;
    SELECT a.「列」, b.「列」 FROM 「表A」 a LEFT JOIN 「表B」 b ON b.「键」 = a.「键」;

    -- 索引 / 事务 / 视图
    SHOW INDEX FROM 「表」;
    CREATE INDEX 「名」 ON 「表」 (「列」);  -- 需保证唯一时写 CREATE UNIQUE INDEX
    DROP INDEX 「名」 ON 「表」;
    START TRANSACTION;  -- 等价 BEGIN / BEGIN WORK
    -- 事务中可先 SAVEPOINT 「名」; 再用 ROLLBACK TO SAVEPOINT 「名」; 部分回滚
    ROLLBACK;  -- 结束本次示例事务；需要保留改动时改用 COMMIT
    CREATE OR REPLACE VIEW 「视图」 AS SELECT id, name FROM 「表」;  -- 可加 WITH CHECK OPTION
    SHOW CREATE VIEW 「视图」;
    DROP VIEW IF EXISTS 「视图」;

    -- 用户 / 诊断
    CREATE USER IF NOT EXISTS '「用户」'@'「主机」' IDENTIFIED BY '「密码」';
    GRANT SELECT, INSERT, UPDATE, DELETE ON 「库」.* TO '「用户」'@'「主机」';
    SHOW GRANTS FOR '「用户」'@'「主机」';
    REVOKE SELECT, INSERT, UPDATE, DELETE ON 「库」.* FROM '「用户」'@'「主机」';
    DROP USER IF EXISTS '「用户」'@'「主机」';
    EXPLAIN SELECT id FROM 「表」 WHERE id = 1;
    SHOW FULL PROCESSLIST;
    SHOW VARIABLES LIKE 'max_connections';
    SHOW GLOBAL STATUS LIKE 'Slow_queries';
    SHOW WARNINGS;
    ```

    每次导出单库都用新文件名。Shell 的 `>` 默认在连接数据库前就会清空同名文件。子 Shell 用 `set -C` 防覆盖，**看到“导出成功”再用**，失败可能留下残缺文件。

    ```shell
    (set -C && mysqldump --single-transaction --set-gtid-purged=OFF \
        -h 「源主机」 -u 「用户」 -p 「源库」 > 「备份.sql」) && echo '导出成功'
    ```

    单库练习省略 `--databases`，默认不生成建库语句。若源实例启用 GTID（全局事务标识），默认 `AUTO` 可能带上其他库的 GTID，分批导入同一实例可能因重叠而失败。这里用 `OFF` 跳过，初始化复制或灾备恢复则按复制方案决定保留哪些。

    **确认导出成功，在隔离实例新建空目标库再导入。** `mysqldump` 默认在建表前写 `DROP TABLE IF EXISTS`。同名表会先被删，中途报错也不会撤销已提交的修改。

    ```shell
    mysql --default-character-set=utf8mb4 -h 「目标主机」 -u 「用户」 -p 「目标库」 < 「备份.sql」
    ```

    已在 `mysql>` 中选好这个空目标库时，也可用 `SOURCE 「路径」` 载入同一份备份。

    >`--single-transaction` 为 InnoDB 表取得一致快照。导出期间应避开对相关表的 DDL；MyISAM 等非事务表无法获得同样的一致性。若还要备份存储过程、函数或事件，加 `--routines --events`。

    </details>

### PostgreSQL

PostgreSQL（简称 PG）是开源的对象关系型数据库管理系统（ORDBMS），由 PostgreSQL Global Development Group 维护。它的前身是加州大学伯克利分校 1986 年发起的 POSTGRES 项目，1996 年更名 PostgreSQL。和 MySQL 一样，PG 用 SQL 读写数据，支持 ACID 事务、MVCC、外键、视图、触发器和存储过程，常用作业务主库。

PG 的常见特点：

- **类型丰富**　除常用的数值、文本、时间类型外，还内置 `jsonb`、数组、范围、枚举、UUID、网络地址、几何、全文检索等类型，也可以建自定义类型。
- **索引和约束灵活**　索引除 B-tree 外还有 GIN、GiST、BRIN、SP-GiST、Hash，可建部分索引、表达式索引；约束支持 `CHECK`、排他约束 `EXCLUDE`、可延迟约束。
- **可扩展**　用 `CREATE EXTENSION` 安装 PostGIS（地理）、pgvector（向量）、pg_trgm（模糊匹配）等；也可自定义函数、运算符。
- **其他**　物化视图、声明式分区、逻辑复制；DDL 也能放在事务里回滚。

连接后先分清以下概念：

- **实例（cluster）**　一个 PostgreSQL 服务及其数据目录，管理多个数据库；角色（role）全实例共用。
- **数据库（database）**　一个连接只能连一个数据库；用 psql 的 `\c` 切换。
- **模式（schema）**　数据库内的命名空间，默认是 `public`；`search_path` 决定未写模式名时按什么顺序查找对象。表建在某个模式里。

表数据存在堆表（heap）中，没有 MySQL 那样按表选择存储引擎的选项；索引可单独选择访问方法。安装、连接和 psql 命令见[上文](#postgresql服务安装启动与连接)。

<a id="postgresql-与-mysql-对比"></a>

**与 MySQL 的主要区别**

以下按 PostgreSQL 17 和 MySQL 8.4（InnoDB）对比。两者都支持事务、索引、复制等常用能力，这里只列容易混淆或踩坑的地方。

1. **库、模式与账号**

    | 对比项 | PostgreSQL | MySQL |
    | --- | --- | --- |
    | 库与模式 | database 下面还能建 schema，默认 `public`；`\c` 切换数据库 | `DATABASE` 与 `SCHEMA` 同义，没有独立的模式层；`USE` 切换数据库 |
    | 跨库查询 | 一个连接只绑定一个 database，不能直接查另一个 database；常联查的表可放同一库的不同 schema，或用 `postgres_fdw`、`dblink` | 有权限就能直接 `库1.表 JOIN 库2.表` |
    | 账号 | 用户和组都叫角色（role），属于实例，全实例共用 | 账号是 `user@host`，按来源主机区分 |
    | 存储引擎 | 无逐表引擎选项，表数据存在堆表；索引可选 B-tree、GIN 等访问方法 | 建表可指定 `ENGINE`，默认 InnoDB，也可选 MyISAM 等 |

1. **数据类型**

    | 类型 | PostgreSQL | MySQL（InnoDB） |
    | --- | --- | --- |
    | 布尔 | `boolean`，值为 `true` / `false` | `BOOLEAN` 是 `TINYINT(1)` 的别名，常用 0 / 1 |
    | 无符号整数 | 没有 `UNSIGNED`；要保证非负可加 `CHECK` 约束 | 支持 `UNSIGNED` |
    | 自增 | `GENERATED ... AS IDENTITY`（标准写法）或 `SERIAL`（隐式创建序列） | `AUTO_INCREMENT` |
    | 文本 | `text` 与 `varchar(n)` 性能相同，后者只多做长度检查 | `VARCHAR(n)`、`TEXT` 等 |
    | JSON | `json` 保留原始文本；[`jsonb`](../../网站前端/前端内容/基础知识.md#postgresql-jsonb) 是二进制格式，可整列建 GIN 索引，支持 `@>` 等运算符 | `JSON`；索引通常借助生成列、函数索引或多值索引 |
    | 数组、范围 | 内置数组 `int[]` 和范围 `tstzrange` 等，可索引 | 无数组、范围类型；可用 JSON 或子表 |
    | 枚举 | `CREATE TYPE ... AS ENUM` 建独立类型，再用于列 | `ENUM('a', 'b')` 直接写在列定义中 |
    | 字节 / UUID | `bytea`；内置 `uuid` 类型，`gen_random_uuid()` 生成 | `BINARY` / `VARBINARY` / `BLOB`；UUID 常存 `CHAR(36)` 或 `BINARY(16)`，用 `UUID()` 生成 |
    | 时间 | `timestamp` 无时区；`timestamptz` 按 UTC 保存、按会话时区显示 | `DATETIME` 无时区；`TIMESTAMP` 按 UTC 保存、按会话时区显示，范围到 2038 年 |
    | 其他 | `inet`、`cidr`、`macaddr` 等网络类型，`tsvector` / `tsquery` 全文类型，几何类型 | 内置空间类型和 `FULLTEXT` 索引；没有 `inet` 等网络类型 |

    >`varchar(n)` 与 `text` 在 PG 中底层相同；`SERIAL` 实际会创建序列并设为列的默认值，新表推荐用标准的 `GENERATED ... AS IDENTITY`。

1. **SQL 写法**

    | 需求 | PostgreSQL | MySQL |
    | --- | --- | --- |
    | 标识符引号 | `"order"`，双引号 | `` `order` ``，反引号 |
    | 未加引号的标识符 | 折成小写；加双引号后区分大小写 | 列名不区分大小写；表名是否区分看 `lower_case_table_names` 和文件系统 |
    | 类型转换 | `'1'::int` 或 `CAST('1' AS integer)` | `CAST('1' AS SIGNED)`；没有 `::` |
    | 字符串拼接 | `a \|\| b` | `CONCAT(a, b)`；`\|\|` 默认是逻辑或 |
    | 大小写不敏感匹配 | `ILIKE` | 默认排序规则不区分大小写，直接用 `LIKE` |
    | 写操作返回行 | `INSERT ... RETURNING id`；`UPDATE`、`DELETE` 也支持 `RETURNING` | 插入用 `LAST_INSERT_ID()`（批量插入只取第一个自增值）；改删无法直接返回 |
    | Upsert | `INSERT ... ON CONFLICT (列) DO UPDATE SET ...` 或 `DO NOTHING` | `INSERT ... ON DUPLICATE KEY UPDATE ...` |
    | 每组取第一行 | `DISTINCT ON (列) ... ORDER BY ...` | 用窗口函数 `ROW_NUMBER()` 或相关子查询 |
    | 全外连接 | `FULL OUTER JOIN` | 没有 `FULL OUTER JOIN`，用左右连接加 `UNION` 模拟 |
    | 注释 | `--`、`/* */` | `--`、`/* */`，另有 `#` |

    >MySQL 的 `#` 注释在 PG 中是语法错误；MySQL 默认用双引号表示字符串，在 PG 里双引号是标识符，字符串只能用单引号。PG 中未加双引号的名字会折成小写，建表时写了 `"Orders"` 后，再写 `orders` 会找不到。

1. **约束、索引与存储**

    | 对比项 | PostgreSQL | MySQL（InnoDB） |
    | --- | --- | --- |
    | 主键与存储 | 表是堆表，主键对应一个唯一索引，数据不按主键顺序存放；`CLUSTER` 可一次性重排 | 按主键聚簇存放，整行在聚簇索引叶子；二级索引叶子保存主键值，查非索引列要回表 |
    | 索引类型 | B-tree、Hash、GiST、GIN、SP-GiST、BRIN。GIN 适合数组、`jsonb`、全文；GiST 适合范围、几何 | 常规索引是 B+ 树；另有 FULLTEXT 和空间索引 |
    | 部分索引 | 可加 `WHERE` 条件，如只对未删除的行建唯一索引 | 不支持；可用生成列加唯一索引或应用层保证 |
    | 表达式索引 | `CREATE INDEX ... ON t (lower(email))` | 8.0.13 起有函数索引，或生成列加索引 |
    | 索引覆盖 | 可用 `INCLUDE (列)` 追加非键列 | 多列索引覆盖，或利用二级索引里保存的主键 |
    | `CHECK` 约束 | 一直支持并执行 | 8.0.16 起才真正执行，此前只解析不检查 |
    | 排他约束 | `EXCLUDE USING gist (...)` 可禁止同一房间的时段重叠 | 无排他约束，需在事务里锁行、查冲突后再写 |
    | 可延迟约束 | 唯一、外键、排他等约束可声明 `DEFERRABLE`，推迟到提交时检查 | 不支持 |
    | 唯一约束和 NULL | 默认允许多个 NULL；PG 15 起可写 `UNIQUE NULLS NOT DISTINCT` | 默认允许多个 NULL |
    | 优化器提示 | 没有 `FORCE INDEX` 之类的索引提示；调 `enable_seqscan` 等只适合排查 | 支持 `FORCE INDEX`、`USE INDEX` 和 optimizer hints |

    >`CREATE INDEX CONCURRENTLY` 不阻塞写入，但不能在事务块里执行；普通 `CREATE INDEX` 会阻塞该表的写入。PG 多数 `ALTER TABLE` 会取得排他表锁，改大表前要确认锁和重写成本。

1. **事务、隔离与并发**

    | 对比项 | PostgreSQL | MySQL（InnoDB） |
    | --- | --- | --- |
    | 默认隔离级别 | `READ COMMITTED`：每条普通查询取新快照 | `REPEATABLE READ`：事务内普通查询沿用第一次一致性读的快照 |
    | 旧版本清理 | 旧行版本留在堆表，由 autovacuum / `VACUUM` 清理；长事务、长快照会拖住清理，表可能膨胀 | 旧版本在 undo 日志里，由 purge 清理 |
    | 语句报错 | 事务进入 aborted 状态，后续语句都报错；要 `ROLLBACK` 或回滚到保存点 | 多数 DML 错误只回滚当前语句，事务通常还能继续；死锁会回滚整笔事务 |
    | DDL | 建表、改表、删表、`TRUNCATE` 均可随事务回滚 | DDL 隐式提交，不能随事务回滚；8.0 的原子 DDL 保证的是崩溃一致性 |
    | 锁定读 | `SELECT ... FOR UPDATE` 只锁命中的行，没有间隙锁；RR 及以上遇到并发更新可能报序列化失败，需要重试 | 默认 RR 下，范围条件的锁定读会加 next-key lock，锁住索引记录和间隙，阻塞其他事务插入 |
    | `SERIALIZABLE` | 可串行化快照隔离（SSI），发现冲突时中止事务 | 主要靠加锁，冲突时等待或死锁回滚 |

    >从 MySQL 过来，最容易忽略的是事务报错后的状态：PG 里一条语句失败，整笔事务就不能再继续，除非事先设了保存点。序列（`nextval()`）不随事务回滚，回滚后可能留空号；MySQL 的 `AUTO_INCREMENT` 也一样。

1. **扩展与其他能力**

    | 能力 | PostgreSQL | MySQL |
    | --- | --- | --- |
    | 扩展 | `CREATE EXTENSION` 安装 PostGIS、pgvector、pg_trgm、btree_gist 等；安装前确认服务端提供该扩展 | 有插件/组件机制，可用的扩展取决于版本和平台 |
    | 物化视图 | 内置，用 `REFRESH MATERIALIZED VIEW` 刷新 | 没有，常用汇总表加定时任务维护 |
    | 全文检索 | 内置 `tsvector`、`tsquery` 和 GIN 索引 | InnoDB 提供 `FULLTEXT` 索引，可用 ngram 分词 |
    | 自定义类型和函数 | 可建枚举、复合类型、范围类型、域；可用多种语言写函数 | 支持存储函数和过程；自定义类型能力有限 |
    | 空间数据 | 常用 PostGIS 扩展 | 内置空间类型和函数 |

1. **运维与生态**

    | 对比项 | PostgreSQL | MySQL（InnoDB） |
    | --- | --- | --- |
    | 备份 | `pg_dump`（单库或指定对象）、`pg_dumpall`（含角色等全局对象）、`pg_basebackup`（物理备份）；配合 WAL 归档做时间点恢复 | `mysqldump`、MySQL Shell 的 `dumpInstance` 等逻辑备份；XtraBackup 等物理备份，配合 binlog 做时间点恢复 |
    | 复制与高可用 | 流复制（物理）和逻辑复制；主从默认异步，自动选主常用 Patroni 等外部组件 | binlog 复制、GTID；Group Replication / InnoDB Cluster 提供多副本和自动选主 |
    | 连接模型 | 每个连接一个后端进程，连接开销较大，常用 PgBouncer 等连接池 | 每个连接一个线程 |
    | 诊断 | `pg_stat_activity`、`pg_stat_statements`、`EXPLAIN (ANALYZE, BUFFERS) SELECT ...` | `SHOW PROCESSLIST`、`performance_schema`、`EXPLAIN ANALYZE` |
    | 登录控制 | `pg_hba.conf` 控制连接来源和认证方式 | 账号 `user@host` 与授权表 |
    | 大版本升级 | 数据目录结构不兼容，需 `pg_upgrade` 或导出后导入 | 可在原数据目录原地升级，跨大版本按官方升级路径逐级进行 |

1. **怎么选**

    常见的按主键读写、条件扣库存、事务和索引优化，两库都能做。需要 `jsonb` 检索、数组/范围类型、排他约束、部分索引、地理或向量扩展，或复杂查询较多时，PG 更省事。团队已熟悉 MySQL 和现有的备份恢复流程、部署平台只提供 MySQL，或需要 InnoDB Cluster 的内置高可用时，继续用 MySQL。选型要看团队经验、部署平台、迁移成本和运维方案，不只是功能多少。

---

## NoSQL 数据库

### MongoDB

<details>
<summary>文档建模、查询与事务</summary>

一条记录是一个 BSON 文档，一组文档是集合（collection）。文档像 JSON 对象，能嵌套、能存数组。同一集合里的字段也可以不同。

- **[BSON](../../网站前端/前端内容/基础知识.md#bson) 与文档建模**

    MongoDB 用带类型的二进制格式 BSON 存储和传输文档。类型、Extended JSON 和 PostgreSQL `jsonb` 的区别见上面链接。

    | 关系 | 优先嵌入 | 优先引用 |
    | --- | --- | --- |
    | 读取方式 | 总是随父对象一起读取 | 经常独立查询 |
    | 生命周期 | 随父对象一起创建和删除 | 可独立修改或复用 |
    | 数据规模 | 数量有明确上限 | 数量可能持续增长 |
    | 典型关系 | 一对少量明细 | 多对多、共享对象、高基数关系 |

    >经常一起读、要原子更新且数量有上限，就考虑嵌入。单个 BSON 文档最多 16 MiB，别让数组无限长。

- **查询与聚合管道**

    按聚合管道一步步算。筛出已付款订单 → 按用户合计金额 → 取出消费最高的 20 人。同额按用户 ID 排，数据不变时，就算第 20 名并列也能稳定取到同一批人。

    金额统一用人民币，`totalAmount` 存整数分。**先查漏填和类型错误。** `$sum` 会忽略非数值，`10` 加字符串 `"20"` 只有 10 分。

    ```javascript
    // 按金额的类型分组，看下各有多少笔。预期只有 int、long，若有 string、missing（缺字段）等先核对订单
    db.orders.aggregate([
      { $match: { status: "PAID" } },
      { $group: { _id: { $type: "$totalAmount" }, count: { $sum: 1 } } }
    ])
    ```

    还要确认每笔订单都有 `userId`，同一用户的 ID 类型也要一致。缺失和 `null` 会被归到同一组，数字 `42` 和字符串 `"42"` 却会分成两组。核对后再看消费排行。

    ```javascript
    db.orders.aggregate([
      { $match: { status: "PAID" } },
      { $group: { _id: "$userId", paidTotal: { $sum: "$totalAmount" } } },
      { $sort: { paidTotal: -1, _id: 1 } },
      { $limit: 20 }
    ])
    ```

    >开头的 `$match` 有机会使用索引。MongoDB 会自动裁剪未使用的字段，`$project` 通常放在末尾指定返回字段。用 `db.orders.explain("executionStats").aggregate(管道数组)` 查看实际扫描的文档数、索引使用情况和执行阶段。

- **索引与 Schema Validation**

    - 复合索引看字段顺序和查询前缀，唯一索引可约束单列或多列。按真实查询建，索引占空间也拖慢写入。
    - 普通集合的 TTL 索引建在一个日期字段或含日期的数组字段上。后台异步删除，**过期和删掉有时间差**，会话鉴权要在读取时查有效期。
    - Schema Validation 可限制必填字段、BSON 类型和值范围。老集合加规则，先想好新写入怎么验、旧文档怎么迁。

- **原子性、事务与高可用**

    - 同一文档改多个字段可原子完成。`updateMany()` 只保证每个文档各自原子。整批同成同败，要在副本集或分片集群上用多文档事务。
    - 副本集提供冗余和故障转移，读副本要考虑延迟。read preference 管读谁，read concern 管能读到什么，write concern 管写成功要等哪些确认。
    - 分片扩容量和吞吐，分片键决定分布、路由和热点。有明确需求、能承担运维成本再用。

</details>

### Redis

Redis 主要在内存里读写。订单、库存以 MySQL 为准，Redis 缓存能重建的结果。会话、计数、排行、限流也可放 Redis，先想清楚丢了会怎样。浏览器调 HTTP API，Redis 连接和凭据留在后端。

1. **什么时候用**

    | 场景 | 用 Redis | 仍以 MySQL 为准 |
    | --- | --- | --- |
    | 热点详情、配置 | 缓存查询结果，带 TTL | 写入和强一致读 |
    | 登录会话 | 可存 Session / token 元数据 | 账号、权限等事实 |
    | 计数、限流 | 固定窗口可用短 Lua 原子执行 `INCR` 并在首次计数时设 TTL，避免两步之间中断留下永久 key | 对账、累计以库为准 |
    | 排行榜 | Sorted Set | 结算、发奖落库 |
    | 简易队列 | List 可入队、出队，Stream 消费组可跟踪待确认消息 | 需随业务提交的事件可在同一数据库事务中写入事件表，再异步投递 |
    | 余额、库存 | 可缓存展示，不作唯一真相 | 扣减走库事务或明确方案 |

    key 可按环境、业务、对象命名，如 `demo:order:88`。能接受多旧、回源多贵，决定 TTL。列表会一直长就限制每个 key 的元素数或字节数。

    - <details>

        <summary>无界列表与大 key</summary>

        把一个用户的所有订单、一个帖子的所有评论塞进同一个 key，会越读越慢。`maxmemory` 限制实例内存，淘汰按整个 key 算。

        | 代价 | 为什么 |
        | --- | --- |
        | 占内存 | 少数活跃用户或热门帖就可能占满实例 |
        | 读得慢 | `GET` 整份 JSON 或 `LRANGE 0 -1` 取全部，传输和客户端处理都贵 |
        | 改得慢 | 一个 String 改一项就要重写整份，失效也要整份回填。Hash 和 List 可按字段或元素改 |
        | 拖慢其他请求 | 同步释放大集合占用命令执行线程，写大值还增加复制流量 |

        1. 详情、配置只留接口需要的字段，给大文本、嵌套列表限长。
        2. 时间线用 `LTRIM` 留最近 N 条。排行只展示前 N 名就缓存 Top N，完整分数留在数据源。
        3. 固定页大小拆 key，如 `demo:order:user:123:p:1`。按天拆也得估单日峰值。
        4. 对需要求交集或去重的 Set，按业务范围和保留期控制成员数量。

        </details>

1. **数据结构**

    **只在本机空白练习实例执行。** 已有 `demo:` 前缀，就整组换一个没用过的前缀。`SET` 会覆盖旧值，`LTRIM` 会删掉指定范围外的元素。

    - <details>

        <summary>怎么读 Redis 命令（语法入门）</summary>

        `redis-cli` 用空格分参数，含空格的值加引号。客户端按协议分开发送命令名和参数。代码块里的 `#` 是说明。

        **通用形状**

        ```text
        命令  key  [参数...]  [选项...]
        ```

        | 位置 | 是什么 | 例子里的词 |
        | --- | --- | --- |
        | 命令 | 动词，全大写习惯写法 | `SET`、`HGET`、`ZADD` |
        | key | 数据名字，你自己定 | `demo:user:42` |
        | 参数 | 值、字段名、分数、下标等 | `'{"id":42}'`、`userId`、`980` |
        | 选项 | 改命令行为的关键字 | `EX 600`（600 秒后过期） |

        **拆一条读**

        ```text
        SET   demo:user:42   '{"id":42,"name":"Ada"}'   EX 600
        │     │              │                          │
        │     │              │                          └─ 选项：600 秒后过期
        │     │              └─ 参数：要存的值（一段 JSON 字符串）
        │     └─ key：环境 demo、对象 user、id 42
        └─ 命令：写入一个 String
        ```

        **常见命令前缀**（帮助记忆，具体类型以命令定义为准）

        | 前缀 | 类型 | 记忆 |
        | --- | --- | --- |
        | （无，如 `SET`/`GET`/`INCR`） | String | 最基础 |
        | `H` | Hash | Hash field |
        | `LPUSH` / `RPUSH` / `BRPOP` | List | 这些列表命令中的 L / R 表示左右两端，B 表示阻塞等待 |
        | `SADD` / `SINTER` | Set | 添加成员 / 取交集 |
        | `Z` | Sorted Set | 有序，带 score |
        | `X` | Stream | 流式消息 |

        **常见选项词**（后面示例会反复出现）

        | 词 | 含义 |
        | --- | --- |
        | `EX 秒` | 多少秒后过期（和 `SET` 连用） |
        | `PX 毫秒` | 多少毫秒后过期 |
        | `SET … NX` | 仅当 key **不存在** 时才写入（常用于锁） |
        | `SET … XX` | 仅当 key **已存在** 时才写入 |
        | `WITHSCORES` | 查出成员时带上分数 |
        | `LIMIT 偏移 条数` | 只取一段结果 |

        **和 SQL 的直觉对照**

        | 你熟悉的 | Redis 里大致对应 |
        | --- | --- |
        | 表名 + 主键 | 一个 **key**（整份数据的名字） |
        | 一行里的列 | Hash 的 **field**，或 String 里整段 JSON |
        | `UPDATE t SET c=1 WHERE id=?` | `HSET key c 1` 改一个字段，`SET key value` 写整个 String。和 `UPDATE` 不同，key 不存在时这两条命令都会新建 |
        | `SELECT c FROM t WHERE id=?` | `HGET key c` 读一个字段，`GET key` 读整个 String |

        >Java 写 `stringRedisTemplate.opsForValue().set(...)`，发出去的还是这些命令。

        </details>

    | 数据结构 | 特点 | 常见用途 |
    | --- | --- | --- |
    | String | 字符串、数字、二进制 | 整份缓存、计数器、开关 |
    | Hash | 一个 key 多个字段 | 只改对象的几个属性 |
    | List | 有序、可重复 | 简单排队、保留最近 N 条 |
    | Set | 无序、不重复 | 标签、去重、交并差 |
    | Sorted Set | 成员唯一，按分数排 | 排行、按分取 Top、延迟队列 |
    | Stream | 按 ID 追加，可裁剪 | 需要消费组、确认（ACK）和重试的消息，也可考虑 MQ |

    - <details>

        <summary>各数据结构怎么选（含示例）</summary>

        1. **String**　要整份读写就直接存，计数也用它。

            ```text
            # 命令  key            值                         选项
            SET    demo:user:42   '{"id":42,"name":"Ada"}'   EX 600
            # → 把用户 42 的详情缓存 600 秒

            INCR   demo:article:9:views
            # → 文章 9 的阅读数 +1；key 不存在时从 0 开始，已有值须可解析为 64 位有符号整数

            SET    demo:feature:dark_mode   1   EX 3600
            # → 功能开关打开，1 小时后过期
            ```

            >经常改 JSON 里的某个字段就用 Hash。计数用 `INCR` 或 `INCRBY`，别先 `GET` 再 `SET`。

        2. **Hash**　像个小对象，`HSET key 字段 值 [字段 值 ...]`。

            ```text
            HSET  demo:article:9:metrics  views  120  likes  8
            # → 文章 9 的两个指标一次写好

            HINCRBY  demo:article:9:metrics  likes  1
            # → likes 字段加 1，返回 9

            HGET  demo:article:9:metrics  views
            # → 只读 views 字段，值仍为 120
            ```

            >Hash 适合按字段读写会话元数据、商品属性或统计指标。字段数量和单个字段的值都会影响内存占用。

        3. **List**　`L` 是左边（头），`R` 是右边（尾），`B` 是阻塞等待。

            先执行 `LLEN demo:queue:email`，返回 0 才继续。若队列里有旧任务，左边刚放进去一条，右边取出的却是旧任务。

            ```text
            LPUSH  demo:queue:email  '{"to":"a@x.com","tpl":"welcome"}'
            # → 从左边推进一条待发邮件

            BRPOP  demo:queue:email  5
            # → 从右边取一条；没有就最多等 5 秒（左进右出 ≈ 队列）

            LPUSH  demo:feed:42  post:9
            LTRIM  demo:feed:42  0  99
            # → 用户 42 时间线塞入 post:9，再只保留下标 0..99（最近 100 条）
            ```

            >`BRPOP` 返回时任务已出队，消费者这时崩溃就可能丢任务。要跟踪未完成任务可用 Stream 消费组。

        4. **Set**　`SADD key 成员...` 加成员，`SISMEMBER` 查成员，`SINTER` 取交集。

            ```text
            SADD  demo:post:9:tags  redis  cache  java
            # → 文章 9 打上三个标签（重复添加无效）

            SISMEMBER  demo:post:9:tags  redis
            # → redis 是不是该文章的标签？返回 1/0

            SADD    demo:user:1:liked  post:7  post:9
            SADD    demo:user:2:liked  post:9  post:12
            SINTER  demo:user:1:liked  demo:user:2:liked
            # → 两人都喜欢 post:9。任一集合不存在时，交集为空
            ```

            >单实例可以直接跑上面的 `SINTER`。Redis Cluster 要求这些 key 在同一哈希槽。集合大了还要算交集计算和传输成本。

        5. **Sorted Set（ZSet）**　按 score（分数）排，`ZADD key 分数 成员 [分数 成员 ...]`。

            ```text
            ZADD  demo:rank:game  980  u:42  1200  u:7
            # →                分数 成员   分数  成员：u:7 分更高

            ZRANGE  demo:rank:game  0  9  REV  WITHSCORES
            # → 从高到低取前 10 名，含分数；下标从 0 开始，两端都包含

            ZADD  demo:delay:jobs  1730003600  job:55
            # → score = 执行时间戳，到点再捞

            ZRANGE  demo:delay:jobs  -inf  1730003600  BYSCORE  LIMIT 0 20
            # → 查询截至给定时间已到期的任务，最多 20 条；任务仍保留在集合中
            ```

            >示例的 `ZRANGE` 写法从 Redis 6.2 起可用。用执行时间作分数能筛出到期任务。多个消费者可能查到同一项，领取要原子，失败要能重试。

        6. **Stream** 按 ID 追加消息。`XADD key * 字段 值 [字段 值 ...]` 中的 `*` 让 Redis 自动生成消息 ID。

            ```text
            XADD  demo:events:order  *  orderId  88  status  paid
            # → 追加一条订单事件；* 表示自动分配 ID

            XGROUP CREATE  demo:events:order  cg1  0  MKSTREAM
            # → 建消费组 cg1；从 ID 0 开始；没有流就建流

            XREADGROUP GROUP  cg1  worker1  COUNT 10  STREAMS  demo:events:order  >
            # → 组 cg1、消费者 worker1，最多读 10 条；> = 尚未派给组内的新消息

            XACK  demo:events:order  cg1  「XREADGROUP 返回的消息 ID」
            # → 业务处理成功后确认，移出本组的待确认列表；消息仍保留在流中
            ```

            >消费者崩溃，其他消费者可用 `XAUTOCLAIM`（Redis 6.2+）认领空闲超时的待确认消息。做完没确认会重复处理，按事件 ID 去重。裁剪时给慢消费者和重试留够时间。

        </details>

1. **原子、Pipeline、事务**

    计数器是 10，两个客户端先 `GET` 再 `SET`，可能都写回 11。各调一次 `INCR` 就得到 12。多条独立命令用 Pipeline 少等几趟网络，后一步依赖前一步的结果就用短 Lua 在服务端判断。

    - <details>

        <summary>原子操作、Pipeline、事务与脚本</summary>

        | 机制 | 解决的问题 | 边界 |
        | --- | --- | --- |
        | 单条命令 | 一次数据结构操作不被打断 | 多条命令之间仍可被穿插 |
        | Pipeline | 连续发送多条命令，再批量读取响应 | 其他客户端的命令可能穿插，批次大小也会影响响应缓冲占用 |
        | `MULTI` / `EXEC` | 排队后连续执行，可配 `WATCH` | 入队报错会放弃整批，执行时报错不回滚，其他命令照跑 |
        | Lua / Redis Functions | 在服务端连续判断和修改数据 | 执行时占用当前节点，脚本报错前已完成的写入会保留 |

        | 对比项 | Redis | MySQL InnoDB 事务 |
        | --- | --- | --- |
        | 基本保证 | 单条原子；`MULTI`/`EXEC` 连续执行、不被插入 | 多条 SQL 提交或回滚 |
        | 执行错误 | `EXEC` 执行队列时，某条失败，其余仍执行 | 许多错误只回滚当前语句，可显式回滚整个未提交事务；死锁受害者会被整笔回滚 |
        | 并发 | `WATCH` 发现 key 被改则放弃 `EXEC`，客户端重试 | 隔离级别、锁、MVCC |
        | 持久 | 崩溃后的可恢复范围取决于 RDB / AOF 和刷盘策略 | 已提交数据的崩溃恢复依赖 redo log 和提交时的刷盘配置 |

        >以上 MySQL 比较针对事务性 DML，许多 DDL 会隐式提交。

        </details>

1. **Cache Aside 与拖垮接口的几种情况**

    商品详情用 Cache Aside（旁路缓存），由应用管缓存。

    - **读**　先查 Redis，命中就返回。没命中再查 MySQL，带 TTL 回填。
    - **写**　先提交 MySQL，再**删缓存**。余额和库存的扣减靠数据库事务或条件更新。

    **删成功了，怎么还有旧值？** 提交到删除之间能读到旧缓存。也可能 A 先查到旧价 10 元，B 改成 12 元并删了缓存，A 才把 10 元填回去。读异步副本也会碰到复制延迟。TTL 限制旧值留多久。怕删除失败，就在改价的事务里记一条失效任务，后台重试。

    | 问题 | 页面/接口上像什么 | 常用处理 |
    | --- | --- | --- |
    | 穿透 | 乱 id / 不存在的资源把数据库打满 | 参数校验、短时缓存空结果 |
    | 击穿 | 单个热门 key 失效，大量请求同时回源 | 合并同一 key 的回填请求、提前刷新 |
    | 雪崩 | 大批 key 同时失效或缓存服务不可用，数据库流量激增 | 分散 TTL、预热；缓存整体不可用时对回源限流或降级 |
    | 污染 | 内存被一次性查询占满 | 合理 TTL、`maxmemory`、淘汰策略 |
    | 热 key | 同一 key 的请求集中在一个节点 | 合并请求；对允许短时旧值的读热点可加本地缓存 |
    | 大 key | 读取、传输或删除单个大值时延迟上升 | 用 `MEMORY USAGE key` 估算占用，按访问方式拆分，删除大集合时可用 `UNLINK` |

    结合命中率、回源量、内存、淘汰数和延迟排查。线上用 `SCAN` 分批扫，客户端控制频率。从游标 0 开始，每次传入上一次返回的游标。**这一批为空也可能没扫完**，返回游标为 0 才结束。`COUNT` 提示每批做多少工作，不保证返回多少个 key。Cluster 的 0 只代表一个节点扫完，每个主分片要各自维护游标，或用支持遍历全部主分片的客户端。扫描期间数据会变，结果可能重复，迁槽时还会漏键。

1. **Java 访问**

    `spring-boot-starter-data-redis` 默认用 Lettuce。共用 key 就要统一序列化。Redis 和数据库分开设超时和重试。`INCR` 已执行但响应丢了，再试一次会多加一次。

    - `@Cacheable` 默认按方法参数生成 key。Spring Data Redis 缓存条目默认不过期，用 `RedisCacheConfiguration.entryTtl(…)` 设置。
    - 在 `RedisCacheManager` 构建器启用 `transactionAware()`，让常规 `put`、`evict`、`clear` 推迟到 Spring 管理的数据库事务提交后执行。此时仍可能失败，补偿见上节。

1. **分布式锁**

    单个 Redis 主节点上，每次申请生成新随机令牌，用 `SET key token NX PX 毫秒数` 加锁。解锁要原子地验令牌再删。Redis 8.4 起用 `DELEX key IFEQ token`，旧版用短 Lua。

    **锁过期了，进程还可能继续写。** A 暂停太久，租期已过，B 拿到锁，A 恢复后仍可能落库。主节点故障也可能因异步复制丢锁。关键写入让目标系统校验单调递增的 fencing token，拒绝旧令牌，或靠数据库约束和条件更新。

1. **过期、内存与持久化**

    - **过期**　TTL 到了就当 key 不存在，内存可能稍后才回收。超过 `maxmemory` 按 `maxmemory-policy` 处理，允许淘汰的 key 可能提前消失。`noeviction` 下要增加内存的写命令可能报错，仍能读。
    - **宕机**　只用 RDB 可能丢掉上次成功快照之后的写入。AOF 靠重放写操作恢复，丢多少看刷盘策略，如 `appendfsync everysec` 通常约一秒。两者可单用、组合或关闭。
    - **误删或整机丢失**　另留独立备份，验证能恢复。

1. **复制与高可用**

    | 方案 | 作用 | 需要注意 |
    | --- | --- | --- |
    | 主从复制 | 保留数据副本，分担允许旧值的读取 | 默认异步，副本可能滞后，单靠复制不会自动选主 |
    | Sentinel | 监控、发现、自动故障转移 | 客户端要支持 Sentinel；故障时已确认写入仍可能丢 |
    | Redis Cluster | 将 16,384 个哈希槽分配到多个主节点，可为各主节点配置副本做故障转移 | 需支持 Cluster 的客户端；多 key 命令（如 `SINTER`）要求同槽，可用相同的哈希标签（如 `{user:42}`）让相关 key 同槽 |

    复制、自动故障转移与备份分别解决副本、服务恢复、历史数据恢复的问题。部署前明确能接受的数据丢失窗口，并演练故障转移和客户端重连。

---

## 知识点备忘

1. **分库分表**

    这里只说按行拆。同机分表能缩小单表，分到多机才可能分摊存储和请求。应用或 ShardingSphere 等中间件负责把请求送到对应库表。

    | 做法 | 做什么 | 例子 |
    | --- | --- | --- |
    | 分表 | 同一库内把一张逻辑表拆成多张物理表 | `orders` → `orders_0` … `orders_15` |
    | 分库 | 将行分布到多个库，各库可沿用同一表名 | `db_0.orders` … `db_3.orders` |

    **用户 42 的订单在哪？** 假设用户 ID 非负，4 个库各有 16 张表。

    - 库号 `user_id % 4`，即 `42 % 4 = 2`。
    - 表号 `⌊user_id / 4⌋ % 16`，即 `10 % 16 = 10`。
    - 查「我的订单」就去 `db_2.orders_10`。只有订单号，要么维护「订单号 → 分片」映射，要么可能查遍所有分片。

    每张表对应 `user_id % 64` 的一个余数。订单行数在 64 个余数间均匀分布，每张表才约有原来的 1/64。写满单机想靠分片分担，还得看谁写得多。同一用户始终写一张表，少数活跃用户也会造成热点。

    各片自增只保证本地唯一。要全局唯一，可用雪花 ID（时间 + 机器号 + 序列，拼成 64 位整数，本地发号），或向发号中心一次领一段连续号，本地逐个用。

    | 解决的问题 | 不解决 / 变难的 |
    | --- | --- |
    | 单表过大、单机吞吐不够 | 全站汇总、复杂 JOIN、全局排序分页 |
    | 单分片故障影响面与单次备份体积缩小（运维对象变多） | 按订单号查但不知 `user_id`（需映射或广播） |
    | 带分片键的读写可以分摊到多机 | 跨库事务需要协调；采用最终一致方案时要处理重试、幂等和对账 |
    | 可单独迁移部分数据以增加容量 | 改路由规则时要搬迁已写入的数据，校验新旧分片后再切换流量 |

    >先测量瓶颈。查询扫描过多可先改索引，历史数据挤占空间可先归档。需要分担单机写入时，再评估分片键能否覆盖主要请求。
1. **dry-run**

    先看工具到底做到了哪一步。

    | 做法 | 能确认什么 | 还得查什么 |
    | --- | --- | --- |
    | 生成 SQL | 迁移对象、顺序、过滤条件 | 语法、权限、现有数据能否通过，光看脚本没法验证 |
    | 读目标库元数据 | 按工具能力识别已应用迁移或结构差异 | 加列、改索引是否重建表，要看引擎、版本和表定义。另估锁等待、耗时和磁盘 |
    | 在隔离库试跑 | 导入或批量改数时，用相同条件查范围，拿代表性数据验类型和约束 | 回滚能撤销哪些影响 |

    **试跑再回滚也会执行语句**，会拿锁、消耗 I/O。PostgreSQL 的 `nextval()` 回滚后可能留空号。MySQL 的 `ALTER TABLE`、`TRUNCATE TABLE` 等隐式提交，事后 `ROLLBACK` 撤不掉。

    >- **查询计划**　普通 `EXPLAIN` 只查看计划。`EXPLAIN ANALYZE` 会实际执行受支持的语句，分析写操作也会修改数据。
    >- **恢复演练**：在隔离环境中从备份恢复，再检查数据并记录耗时，才能验证恢复目标。

    >**工具示例**：Flyway Teams 的 dry run 可输出待执行的 SQL 迁移。Liquibase 的 `update-sql` 用于审阅将要执行的 SQL。Prisma 的 `migrate diff --script` 输出两份结构间的差异，覆盖范围限于 Prisma 支持的特性。
