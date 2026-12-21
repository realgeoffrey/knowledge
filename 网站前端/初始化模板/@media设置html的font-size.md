WAP 和 PC 是两套独立示例，按页面选用。移动端配合 `<meta name="viewport" content="width=device-width, initial-scale=1">`。

每档按 `断点宽度 / 32` 设置根字号。e.g. 视口宽 375px 时命中 352px 这一档，`1rem = 11px`，`32rem = 352px`。视口宽 384px 时，`1rem = 12px`，`32rem = 384px`。

>媒体查询只设置字号。要限制内容区的宽度，可再写 `.page { max-width: 32rem; margin: 0 auto; }`。窄于最小断点时仍用初始字号，若把容器写死为 `width: 32rem`，可能横向溢出。

```css
/* WAP 端，根字号从 10px 到 20px，每增加 32px 视口宽度升一档 */
html {font-size: 10px;}
@media (min-width: 352px) {
  html {font-size: 11px;}
}
@media (min-width: 384px) {
  html {font-size: 12px;}
}
@media (min-width: 416px) {
  html {font-size: 13px;}
}
@media (min-width: 448px) {
  html {font-size: 14px;}
}
@media (min-width: 480px) {
  html {font-size: 15px;}
}
@media (min-width: 512px) {
  html {font-size: 16px;}
}
@media (min-width: 544px) {
  html {font-size: 17px;}
}
@media (min-width: 576px) {
  html {font-size: 18px;}
}
@media (min-width: 608px) {
  html {font-size: 19px;}
}
@media (min-width: 640px) {
  html {font-size: 20px;}
}
/* /WAP端媒体查询 */
```

```css
/* PC 端，根字号从 30px 到 80px，每增加 32px 视口宽度升一档 */
html {font-size: 30px;}
@media (min-width: 992px) {
  html {font-size: 31px;}
}
@media (min-width: 1024px) {
  html {font-size: 32px;}
}
@media (min-width: 1056px) {
  html {font-size: 33px;}
}
@media (min-width: 1088px) {
  html {font-size: 34px;}
}
@media (min-width: 1120px) {
  html {font-size: 35px;}
}
@media (min-width: 1152px) {
  html {font-size: 36px;}
}
@media (min-width: 1184px) {
  html {font-size: 37px;}
}
@media (min-width: 1216px) {
  html {font-size: 38px;}
}
@media (min-width: 1248px) {
  html {font-size: 39px;}
}
@media (min-width: 1280px) {
  html {font-size: 40px;}
}
@media (min-width: 1312px) {
  html {font-size: 41px;}
}
@media (min-width: 1344px) {
  html {font-size: 42px;}
}
@media (min-width: 1376px) {
  html {font-size: 43px;}
}
@media (min-width: 1408px) {
  html {font-size: 44px;}
}
@media (min-width: 1440px) {
  html {font-size: 45px;}
}
@media (min-width: 1472px) {
  html {font-size: 46px;}
}
@media (min-width: 1504px) {
  html {font-size: 47px;}
}
@media (min-width: 1536px) {
  html {font-size: 48px;}
}
@media (min-width: 1568px) {
  html {font-size: 49px;}
}
@media (min-width: 1600px) {
  html {font-size: 50px;}
}
@media (min-width: 1632px) {
  html {font-size: 51px;}
}
@media (min-width: 1664px) {
  html {font-size: 52px;}
}
@media (min-width: 1696px) {
  html {font-size: 53px;}
}
@media (min-width: 1728px) {
  html {font-size: 54px;}
}
@media (min-width: 1760px) {
  html {font-size: 55px;}
}
@media (min-width: 1792px) {
  html {font-size: 56px;}
}
@media (min-width: 1824px) {
  html {font-size: 57px;}
}
@media (min-width: 1856px) {
  html {font-size: 58px;}
}
@media (min-width: 1888px) {
  html {font-size: 59px;}
}
@media (min-width: 1920px) {
  html {font-size: 60px;}
}
@media (min-width: 1952px) {
  html {font-size: 61px;}
}
@media (min-width: 1984px) {
  html {font-size: 62px;}
}
@media (min-width: 2016px) {
  html {font-size: 63px;}
}
@media (min-width: 2048px) {
  html {font-size: 64px;}
}
@media (min-width: 2080px) {
  html {font-size: 65px;}
}
@media (min-width: 2112px) {
  html {font-size: 66px;}
}
@media (min-width: 2144px) {
  html {font-size: 67px;}
}
@media (min-width: 2176px) {
  html {font-size: 68px;}
}
@media (min-width: 2208px) {
  html {font-size: 69px;}
}
@media (min-width: 2240px) {
  html {font-size: 70px;}
}
@media (min-width: 2272px) {
  html {font-size: 71px;}
}
@media (min-width: 2304px) {
  html {font-size: 72px;}
}
@media (min-width: 2336px) {
  html {font-size: 73px;}
}
@media (min-width: 2368px) {
  html {font-size: 74px;}
}
@media (min-width: 2400px) {
  html {font-size: 75px;}
}
@media (min-width: 2432px) {
  html {font-size: 76px;}
}
@media (min-width: 2464px) {
  html {font-size: 77px;}
}
@media (min-width: 2496px) {
  html {font-size: 78px;}
}
@media (min-width: 2528px) {
  html {font-size: 79px;}
}
@media (min-width: 2560px) {
  html {font-size: 80px;}
}
/* /PC端媒体查询 */
```

>每档从标出的宽度起生效。e.g. WAP 端在 351.5px 时仍用 10px，从 352px 起用 11px。若要在同样的上下限之间连续缩放，可单独用 `html { font-size: clamp(10px, 3.125vw, 20px); }`，其中 `3.125vw = 100vw / 32`。
