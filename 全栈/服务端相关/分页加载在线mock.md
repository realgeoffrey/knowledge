# 分页加载在线mock

需要搜索、分页和总数一起测，可用 DummyJSON。只练「加载更多」，Random User 就够了。表中 — 表示示例未提供。

| 服务 | 搜索 | 分页起点 | 每页大小 | 总条数 | 示例链接 |
| --- | --- | --- | --- | --- | --- |
| DummyJSON User Search | `q=em` | `skip=0` | `limit=10` | body `total` | <https://dummyjson.com/users/search?q=em&limit=10&skip=0> |
| GitHub Search | `q=stars:%3E100000` | `page=1` | `per_page=5` | body `total_count`，有限流，最多取前 1,000 条 | <https://api.github.com/search/repositories?q=stars:%3E100000&page=1&per_page=5> |
| JSONPlaceholder | `q=voluptas` | `_start=0` 或 `_page=1` | `_limit=10` | header `X-Total-Count` | <https://jsonplaceholder.typicode.com/posts?q=voluptas&_start=0&_limit=10><br><https://jsonplaceholder.typicode.com/posts?q=voluptas&_page=1&_limit=10> |
| MockAPI.io 包装版 | `search=Analyst` | `page=1` | `limit=10` | body `total`，与 `data` 同级，取决于配置 | <https://61273138c2e8920017bc0b3c.mockapi.io/api/users?page=1&limit=10&search=Analyst> |
| MockAPI.io 数组示例 | `search=admin` | `page=1` | `limit=10` | 直接返回数组，取决于配置 | <https://660d2bd96ddfa2943b33731c.mockapi.io/api/users?page=1&limit=10&search=admin> |
| PokéAPI | — | `offset=0` | `limit=10` | body `count` | <https://pokeapi.co/api/v2/pokemon?offset=0&limit=10> |
| Platzi Fake Store | 按标题过滤，如 `title=shirt` | `offset=0` | `limit=10` | — | <https://api.escuelajs.co/api/v1/products?offset=0&limit=10&title=shirt> |
| Random User | — | `page=1` | `results=10` | — | <https://randomuser.me/api/?page=1&results=10&seed=abc> |
