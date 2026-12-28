# 在 Mobbin 中查图

只在获准联网且已授权时读取。根据工具实际支持的参数调整。

先 `search_flows`，再 `search_screens`，官网局部可用 `search_sections`。流程能看出前后步骤，单页只用来补缺。

- 查询用英文短句，一次只搜一种页面或一条流程，不堆关键词。`banking app onboarding` 比 `onboarding, signup, KYC` 准。
- 附加条件最多 3 个，而且只写题目里真有的。自己猜的（「有头像」「有年付开关」）会把结果收窄到你预想的样子。平台用 `platform` 选，不写进查询；不写 modern、clean 这类形容词。
- 要比较几种做法时，写那个部位，不写其中一种做法：搜 `paywall with plan cards`，不搜 `paywall with yearly toggle`。
- 没点名竞品时先不带 App 名搜一轮看有哪些家，再按「App 名 + 流程」逐家搜；已点名就直接逐家搜。
- **搜到先核对 App 名**。写了 App 名也可能混进别家，不是那家的不能算。
- 单页搜索的 `mode`：先用 `standard`，特定细节仍查不到且允许使用额度时再考虑 `deep`。`deep` 会丢掉不太像的，返回少不等于 Mobbin 没有。
- 结果对但不够：查询不变，单页把看过的编号放进 `exclude_screen_ids`，流程翻 `page`。结果不对：改查询，不是加大条数。
- 付费、授权、权限这类页面常藏在新手流程里，再单独搜一次「App 名 + onboarding」。
- `output_destination` 填 `doc`；`task_intent` 全程用同一句英文概括，不写公司名、内部项目名和用户原话，因为它会发给 Mobbin。
- 流程每次 limit 2–3，单页每次 6 以内；图太多会挤掉上下文。
- 一家换两种说法还搜不到，题目不限平台时再换 iOS / web 试一次；还没有就记进「没找到」，不拿别家凑，也不凭记忆写。
- 收到付费或额度限制时展示原提示并停止检索。有可用的本地截图就按现有范围继续，缺图再请用户补充。

## 获取原图

每条流程通常只返回部分小预览，部分步骤可能没展示。只凭预览写，会漏掉步骤或把价格看错。

picks 放整条流程；报告只从里面挑能支撑判断的图，保留必要的前后步骤。保留已有本机图清单，把选中的流程追加到输出文件夹的 `picks.json`：

```json
[{"id":"claude","app":"Claude","name":"Subscribe to Claude Pro","url":"https://mobbin.com/flows/…",
  "screens":[{"id":"screen_1","image_url":"https://mobbin.com/api/mcp/short/…"},{"id":"screen_2","image_url":"https://mobbin.com/api/mcp/short/…"}]}]
```

每条流程用不同的 `id`（仅小写字母、数字、短横线）。`url` 去掉问号后面的参数。单页也这样写，只是 screens 里一张，url 用 screens 链接，name 自己起一个短名。然后：

```bash
python3 "<skill>/scripts/report.py" fetch "<输出文件夹>"
```

它会下载原图到 `img/`（如 `claude-01.webp`），并拼成 `sheets/` 下的看图用大图。文件名里的「01到04」就是从左到右的图号。用看图工具把每张拼图都看完；长图、横图会单独成一张。小字、价格看不清就打开 `img/` 里那张原图。临时链接可能过期，保留原图、picks.json 和 report.json。脚本在 img/.sources.json 记录来源和文件指纹。旧目录首次生成时先手工核对图片与清单。来源、顺序或图片改变时换新编号或新目录，重新取图和看图。
